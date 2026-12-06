"""DreamHAT (BGT60TR13C) localization — the official MMW-HAT Example 2 pipeline.

Ported from the DreamRF MMW-HAT-Release ``example_2_track`` scripts
(``internal/fft_spectrum.py``, ``internal/doppler.py``, ``internal/DBF.py``,
``signal_proc.py``) which carry the Infineon BSD licence and are already
vendored under ``thothcraft-iot/firmware/room-node/WS/MMW-HAT``. The port
drops the GUI/UDP machinery and the scipy dependency (the Blackman-Harris
windows are computed in closed form) but keeps the signal chain identical:

    raw ADC frame (rx × chirps × samples)
        → per-antenna MTI + range FFT + Doppler FFT   (DopplerAlgo)
        → digital beamforming across 3 RX antennas     (DBF)
        → range×azimuth energy map
        → dead-zone crop + argmax + SNR gate vs median noise floor
        → persistence: min consecutive frames + max position jump
        → polar → Cartesian location + decaying occupancy map

This is the pipeline that produces *real* x/y localisation. The legacy
adapter payload reshaped raw FFT magnitudes into a grid labelled ``xy_map``
— bin indices, not metres — which is what consumers rendered as a heat map.
"""

from __future__ import annotations

import json
import math
import os
from collections import deque
from typing import Any, Dict, List, Optional, Sequence

import numpy as np

# Defaults match MMW-HAT-Release/example_2_track/config/processing_config.json.
DEFAULT_PROCESSING_CONFIG: Dict[str, Any] = {
    "num_beams": 55,
    "max_angle_deg": 40,
    "buffer_len": 10,
    "buffer_decay": 0.8,
    "max_x": 5,
    "max_y": 5,
    "spatial_resolution": 0.025,
    "marker_half_width_m": 0.1,
    "dead_zone": 1.0,
    "detection": {
        "num_frames": 5,
        "range_win": 0.25,
        "angle_win": 10,
        "threshold_db": 8.0,
        "min_consecutive_frames": 2,
        "max_position_jump_m": 0.75,
    },
}


def _blackmanharris(n: int) -> np.ndarray:
    """Four-term Blackman-Harris window — same coefficients scipy uses."""
    if n <= 1:
        return np.ones(max(n, 1), dtype=np.float64)
    k = np.arange(n, dtype=np.float64)
    t = 2.0 * np.pi * k / (n - 1)
    return 0.35875 - 0.48829 * np.cos(t) + 0.14128 * np.cos(2 * t) - 0.01168 * np.cos(3 * t)


def fft_spectrum(mat: np.ndarray, range_window: np.ndarray) -> np.ndarray:
    """Per-chirp range FFT with DC removal + windowing (official Step 1–4)."""
    numchirps, chirpsamples = np.shape(mat)
    avgs = np.average(mat, 1).reshape(numchirps, 1)
    mat = mat - avgs
    mat = np.multiply(mat, range_window)
    zp1 = np.pad(mat, ((0, 0), (0, chirpsamples)), 'constant')
    range_fft = np.fft.fft(zp1) / chirpsamples
    return 2 * range_fft[:, range(int(chirpsamples))]


class DopplerAlgo:
    """Range-Doppler map for one antenna (official example 2, MTI included)."""

    def __init__(self, radar_config: Dict[str, Any], num_ant: int, mti_alpha: float = 0.8):
        self.num_chirps_per_frame = radar_config['num_chirps_per_frame']
        self.num_samples_per_chirp = radar_config['num_samples_per_chirp']
        self.range_window = _blackmanharris(self.num_samples_per_chirp).reshape(1, self.num_samples_per_chirp)
        self.doppler_window = _blackmanharris(self.num_chirps_per_frame).reshape(1, self.num_chirps_per_frame)
        self.mti_alpha = mti_alpha
        self.mti_history = np.zeros(
            (self.num_chirps_per_frame, self.num_samples_per_chirp, num_ant),
            dtype=complex)

    def compute_doppler_map(self, data: np.ndarray, i_ant: int) -> np.ndarray:
        # Step 1 - remove average from signal (mean removal)
        data = data - np.average(data)
        # Step 2 - MTI processing to remove static objects
        data_mti = data - self.mti_history[:, :, i_ant]
        self.mti_history[:, :, i_ant] = data * self.mti_alpha + self.mti_history[:, :, i_ant] * (1 - self.mti_alpha)
        # Step 3 - range FFT for the frame
        fft1d = np.transpose(fft_spectrum(data_mti, self.range_window))
        # Step 4 - Doppler window + padded FFT, zero speed at centre
        fft1d = np.multiply(fft1d, self.doppler_window)
        zp2 = np.pad(fft1d, ((0, 0), (0, self.num_chirps_per_frame)), "constant")
        fft2d = np.fft.fft(zp2) / self.num_chirps_per_frame
        return np.fft.fftshift(fft2d, (1,))


class DBF:
    """Digital beamforming — steering vectors at d=λ/2 (official example 2)."""

    def __init__(self, num_antennas: int, num_beams: int = 27,
                 max_angle_degrees: float = 45, d_by_lambda: float = 0.5):
        angle_vector = np.radians(np.linspace(-max_angle_degrees, max_angle_degrees, num_beams))
        weights = np.zeros((num_antennas, num_beams), dtype=complex)
        for iBeam in range(num_beams):
            angle = angle_vector[iBeam]
            for iAntenna in range(num_antennas):
                weights[iAntenna, iBeam] = np.exp(
                    1j * 2 * np.pi * iAntenna * d_by_lambda * np.sin(angle))
        self.weights = weights[::-1, :]  # compensate phase in a reversed order

    def run(self, range_doppler: np.ndarray) -> np.ndarray:
        num_samples, num_chirps, num_antennas = range_doppler.shape
        num_antennas_internal, num_beams = self.weights.shape
        assert num_antennas == num_antennas_internal
        range_doppler = range_doppler[:, :, :, np.newaxis]
        rd_beam_formed = np.matmul(self.weights.T, range_doppler)
        return rd_beam_formed[:, :, :, 0]


def range_angle_map_2_x_y_map_binary(polar_image, r, theta, x, y, sz):
    output = np.zeros((len(x), len(y)))
    indices = np.nonzero(polar_image)
    for idx_0, idx_1 in zip(indices[0], indices[1]):
        r_temp = r[idx_0]
        theta_temp = np.deg2rad(theta[idx_1])
        x_temp = r_temp * np.cos(theta_temp)
        y_temp = r_temp * np.sin(theta_temp)
        x_idx = np.argmin(np.abs(x - x_temp))
        y_idx = np.argmin(np.abs(y - y_temp))
        output[np.max([0, x_idx - sz]):np.min([len(x) - 1, x_idx + sz]),
               np.max([0, y_idx - sz]):np.min([len(y) - 1, y_idx + sz])] = 1
    return output


class SigProc:
    """Official Example 2 tracker: frame → (xy map, location [fwd, lat] m, score)."""

    def __init__(self, processing_config: Dict[str, Any], radar_config: Dict[str, Any]):
        self.processing_config = {**DEFAULT_PROCESSING_CONFIG, **(processing_config or {})}
        # Deep-merge the detection block so partial overrides keep defaults.
        det = {**DEFAULT_PROCESSING_CONFIG["detection"],
               **((processing_config or {}).get("detection") or {})}
        self.processing_config["detection"] = det
        self.radar_config = radar_config
        self.num_beams = self.processing_config["num_beams"]
        self.max_angle_deg = self.processing_config["max_angle_deg"]
        self.num_rx_antennas = self.radar_config['num_antennas']
        self.xy_map_buffer = deque(maxlen=self.processing_config["buffer_len"])
        self.location_buffer = deque(maxlen=self.processing_config["buffer_len"])
        self.buffer_decay = self.processing_config["buffer_decay"]
        bw = self.radar_config['bandwidth']
        c = 3e8
        self.max_range_m = c / (2 * bw) * self.radar_config['num_samples_per_chirp'] / 2
        self.range_bin = np.arange(0, self.radar_config['num_samples_per_chirp']) \
            * self.max_range_m / self.radar_config['num_samples_per_chirp']
        self.angle_bin = np.linspace(-self.max_angle_deg, self.max_angle_deg, self.num_beams)
        self.x_bin = np.arange(0, self.processing_config["max_x"], self.processing_config["spatial_resolution"])
        self.y_bin = np.arange(-self.processing_config["max_y"], self.processing_config["max_y"],
                               self.processing_config["spatial_resolution"])
        self.xy_marker_half_width_cells = max(
            1, int(np.ceil(
                self.processing_config.get("marker_half_width_m", 0.1)
                / self.processing_config["spatial_resolution"])))
        self.dead_zone = self.processing_config["dead_zone"]

        self.detection_num_frames = det["num_frames"]
        self.detection_range_win = det["range_win"]
        self.detection_angle_win = det["angle_win"]
        self.detection_threshold_db = float(det.get("threshold_db", 8.0))
        self.detection_min_frames = max(1, int(det.get("min_consecutive_frames", 2)))
        self.detection_max_jump_m = max(0.0, float(det.get("max_position_jump_m", 0.75)))
        self._candidate_location = None
        self._candidate_frames = 0
        self.last_detection: Dict[str, Any] = {
            "detected": False,
            "snr_db": None,
            "threshold_db": self.detection_threshold_db,
            "peak_power_db": None,
            "noise_floor_db": None,
        }

        self.doppler = DopplerAlgo(self.radar_config, self.num_rx_antennas)
        self.dbf = DBF(self.num_rx_antennas, num_beams=self.num_beams,
                       max_angle_degrees=self.max_angle_deg)
        self._last_rd_spectrum: Optional[np.ndarray] = None
        self._last_beam_range_energy: Optional[np.ndarray] = None

    def range_angle_map(self, frame: np.ndarray) -> np.ndarray:
        # frame: (num_rx_antennas × num_chirps_per_frame × num_samples_per_chirp)
        rd_spectrum = np.zeros(
            (self.radar_config['num_samples_per_chirp'],
             2 * self.radar_config['num_chirps_per_frame'],
             self.num_rx_antennas), dtype=complex)
        for i_ant in range(self.num_rx_antennas):
            rd_spectrum[:, :, i_ant] = self.doppler.compute_doppler_map(frame[i_ant, :, :], i_ant)
        rd_beam_formed = self.dbf.run(rd_spectrum)
        beam_range_energy = np.linalg.norm(rd_beam_formed, axis=1) / np.sqrt(self.num_beams)
        self._last_rd_spectrum = rd_spectrum
        self._last_beam_range_energy = beam_range_energy
        return beam_range_energy

    def target_validation(self, beam_range_energy, range_idx, angle_idx):
        range_resolution = self.range_bin[1] - self.range_bin[0]
        range_win_half_len = int(self.detection_range_win / range_resolution / 2)
        range_win_half_len = np.min((range_win_half_len, range_idx))
        range_win_half_len = np.min((range_win_half_len, len(self.range_bin) - 1 - range_idx))
        angle_resolution = self.angle_bin[1] - self.angle_bin[0]
        angle_win_half_len = int(self.detection_angle_win / angle_resolution / 2)
        angle_win_half_len = np.min((angle_win_half_len, angle_idx))
        angle_win_half_len = np.min((angle_win_half_len, len(self.angle_bin) - 1 - angle_idx))
        return not (range_win_half_len < 2 or angle_win_half_len < 2)

    def target_detection(self, beam_range_energy):
        range_resolution = self.range_bin[1] - self.range_bin[0]
        range_clear_idx = int(self.dead_zone / range_resolution)
        beam_range_energy_cropped = beam_range_energy[range_clear_idx:, :]
        range_idx, angle_idx = np.unravel_index(
            beam_range_energy_cropped.argmax(), beam_range_energy_cropped.shape)
        range_idx += range_clear_idx

        # An argmax always exists, even in an empty room. Treat it as a target
        # only when it rises sufficiently above the frame's robust noise floor.
        eps = np.finfo(float).tiny
        peak_power = float(beam_range_energy[range_idx, angle_idx])
        noise_floor = float(np.median(beam_range_energy_cropped))
        snr_db = float(10.0 * np.log10(max(peak_power, eps) / max(noise_floor, eps)))
        candidate_range = float(self.range_bin[range_idx])
        candidate_angle = float(self.angle_bin[angle_idx])
        candidate_xy = np.array([
            candidate_range * np.cos(np.deg2rad(candidate_angle)),
            candidate_range * np.sin(np.deg2rad(candidate_angle)),
        ])

        beam_range_map = np.zeros_like(beam_range_energy)
        above_threshold = (
            self.target_validation(beam_range_energy, range_idx, angle_idx)
            and np.isfinite(snr_db)
            and snr_db >= self.detection_threshold_db
        )
        if above_threshold:
            if (self._candidate_location is not None
                    and np.linalg.norm(candidate_xy - self._candidate_location) <= self.detection_max_jump_m):
                self._candidate_frames += 1
            else:
                self._candidate_frames = 1
            self._candidate_location = candidate_xy
        else:
            self._candidate_location = None
            self._candidate_frames = 0

        detected = above_threshold and self._candidate_frames >= self.detection_min_frames
        if detected:
            beam_range_map[range_idx, angle_idx] = 1
            self.location_buffer.append([self.range_bin[range_idx], self.angle_bin[angle_idx]])
        else:
            self.location_buffer.append(None)

        self.last_detection = {
            "detected": bool(detected),
            "snr_db": snr_db,
            "threshold_db": self.detection_threshold_db,
            "peak_power_db": float(10.0 * np.log10(max(peak_power, eps))),
            "noise_floor_db": float(10.0 * np.log10(max(noise_floor, eps))),
        }

        xy_map = range_angle_map_2_x_y_map_binary(
            beam_range_map, self.range_bin, self.angle_bin,
            self.x_bin, self.y_bin, self.xy_marker_half_width_cells)
        self.xy_map_buffer.append(xy_map)

        weights = self.buffer_decay ** np.arange(len(self.xy_map_buffer))
        weights = weights[::-1]
        weights = weights[:, np.newaxis, np.newaxis]
        final_xy_map = np.max(np.array(self.xy_map_buffer) * weights, axis=0)

        latest_target_detection_idx = None
        for i in range(len(self.location_buffer)):
            if self.location_buffer[len(self.location_buffer) - 1 - i] is not None:
                latest_target_detection_idx = i
                break

        if latest_target_detection_idx is None or latest_target_detection_idx > self.detection_num_frames:
            location = np.array([np.nan, np.nan])
            score = np.nan
        else:
            last_valid_location = self.location_buffer[len(self.location_buffer) - 1 - latest_target_detection_idx]
            r = last_valid_location[0]
            theta = last_valid_location[1]
            location = np.array([r * np.cos(np.deg2rad(theta)), r * np.sin(np.deg2rad(theta))])
            score = self.buffer_decay ** latest_target_detection_idx

        return final_xy_map, location, score

    def update(self, frame: np.ndarray):
        beam_range_energy = self.range_angle_map(frame)
        final_xy_map, location, score = self.target_detection(beam_range_energy)
        gui_plot = {"x_axis": self.x_bin, "y_axis": self.y_bin, "map": final_xy_map}
        return location, score, gui_plot


def _downsample(m: np.ndarray, rows: int, cols: int) -> List[List[float]]:
    """Block-average a 2-D map down to rows×cols for the wire."""
    ys = np.linspace(0, m.shape[0], rows + 1).astype(int)
    xs = np.linspace(0, m.shape[1], cols + 1).astype(int)
    out: List[List[float]] = []
    for i in range(rows):
        row = []
        for j in range(cols):
            block = m[ys[i]:max(ys[i + 1], ys[i] + 1), xs[j]:max(xs[j + 1], xs[j] + 1)]
            row.append(float(block.mean()))
        out.append(row)
    return out


def _sparse(m: np.ndarray, cap: int = 400) -> List[List[float]]:
    """Non-zero cells of a decayed binary map → [[row, col, value], …]."""
    idx = np.argwhere(m > 0)
    return [[int(r), int(c), round(float(m[r, c]), 4)] for r, c in idx[:cap]]


def frame_payload(frame: np.ndarray, sigproc: SigProc,
                  map_rows: int = 24, map_cols: int = 24) -> Dict[str, Any]:
    """One ADC frame → payload fields carrying the official Example 2 output.

    Returns the *real* range×azimuth energy map (``xy_map``), the tracked
    target ``location`` in metres (sensor-local: [forward, lateral]), the
    persistence ``score``, ``detection`` diagnostics, the axis metadata
    consumers need to scale the map, plus a sparse Cartesian occupancy map.
    """
    arr = np.asarray(frame)
    location, score, gui_plot = sigproc.update(arr)
    beam_range = sigproc._last_beam_range_energy

    loc: List[Optional[float]] = [
        float(v) if np.isfinite(v) else None for v in np.asarray(location, dtype=float)
    ]
    loc_score = float(score) if np.isfinite(score) else None

    rd = sigproc._last_rd_spectrum
    range_profile = (
        np.mean(np.abs(rd) ** 2, axis=(1, 2)).tolist()
        if isinstance(rd, np.ndarray) and rd.ndim == 3 else []
    )

    return {
        "encoding": "radar_frame",
        "shape": list(arr.shape),
        # Real beamformed range × azimuth energy (was: raw magnitude reshape).
        "xy_map": _downsample(beam_range, map_rows, map_cols)
                  if isinstance(beam_range, np.ndarray) else [],
        # Detection SNR (peak vs median floor of the beamformed map) — the
        # field the "4 dB rule" occupancy models actually mean.
        "snr_db": round(float(sigproc.last_detection["snr_db"]), 3)
                  if sigproc.last_detection["snr_db"] is not None else 0.0,
        "range_profile": [round(float(v), 6) for v in range_profile[:128]],
        "energy": float((beam_range ** 2).mean()) if isinstance(beam_range, np.ndarray) else 0.0,
        # Example 2 localisation products (sensor-local metres).
        "location": loc,
        "location_score": loc_score,
        "detection": dict(sigproc.last_detection),
        "range_m": round(float(sigproc.max_range_m), 3),
        "angle_deg": [float(sigproc.angle_bin[0]), float(sigproc.angle_bin[-1])],
        # Sparse decayed occupancy map in Cartesian (x fwd m, y lat m).
        "cartesian": {
            "x_m": [float(sigproc.x_bin[0]), float(sigproc.x_bin[-1])],
            "y_m": [float(sigproc.y_bin[0]), float(sigproc.y_bin[-1])],
            "resolution_m": float(sigproc.processing_config["spatial_resolution"]),
            "sparse": _sparse(np.asarray(gui_plot["map"], dtype=float)),
        },
        "native_pipeline": "dreamhat_example2_track",
    }


def load_radar_config_from_settings(settings_path: str) -> Dict[str, Any]:
    """Parse a BGT60TR13C settings JSON (Radar Fusion GUI export)."""
    with open(settings_path) as fh:
        setting = json.load(fh)
    frame_sequence = setting["sequence"][0]["sequence"]
    frame = frame_sequence[0]
    if frame["type"] != "loop":
        raise ValueError("Invalid frame type in settings.")
    chirp = frame["sequence"][0]
    if chirp["type"] != "chirp":
        raise ValueError("Invalid chirp type in settings.")
    rx_mask = chirp["rx_mask"]
    return {
        "frame_rate": 1 / setting["sequence"][0]["repetition_time_s"],
        "chirp_rate": 1 / frame["repetition_time_s"],
        "num_chirps_per_frame": frame["num_repetitions"],
        "num_samples_per_chirp": chirp["num_samples"],
        "num_antennas": bin(rx_mask).count("1"),
        "rx_mask": rx_mask,
        "bandwidth": chirp["end_frequency_Hz"] - chirp["start_frequency_Hz"],
        "sample_rate": chirp["sample_rate_Hz"],
    }


def create_sigproc(radar_config: Dict[str, Any],
                   processing_config: Optional[Dict[str, Any]] = None,
                   processing_config_path: Optional[str] = None) -> SigProc:
    """Build the stateful Example 2 tracker for one open radar handle."""
    cfg = dict(processing_config or {})
    if processing_config_path and os.path.isfile(processing_config_path):
        with open(processing_config_path) as fh:
            cfg = {**cfg, **json.load(fh)}
    return SigProc(cfg, radar_config)


__all__ = [
    "DBF", "DopplerAlgo", "SigProc", "DEFAULT_PROCESSING_CONFIG",
    "fft_spectrum", "range_angle_map_2_x_y_map_binary",
    "frame_payload", "create_sigproc", "load_radar_config_from_settings",
]

# `whispy-model-occ.tools.build_hier_bundle`

<small>`whispy-model-occ/tools/build_hier_bundle.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-model-occ/tools/build_hier_bundle.py)</small>

Assemble models/hier_late.joblib from the frozen revision-3 ICC
artifacts (radar/E2/outputs/frozen_v3 + radar/E1/outputs/pca_deep).

The bundle carries everything OccHierModel needs at predict time:
  views    trained {model, scaler, fill, columns} dicts, 5 RF seeds for
           CSI/radar, 5 GBM seeds for early fusion
  hierarchy  level-2/level-3 scaler+PCA pairs per modality
  level1   (sc, pca) level-1 bases fitted on training seconds
  thresholds per-view validation-tuned cutoffs (selection.json)

Weights were trained on the balanced train split and every threshold
was tuned on the validation split by the frozen_v3 pipeline — the
bundle only repackages them, nothing is refit here.

Run:  python tools/build_hier_bundle.py [radar_root]

**`RADAR`** = `Path(sys.argv[1] if len(sys.argv) > 1 else 'C:\\Users\\ggad\\Desktop\\radar')`

**`FV3`** = `RADAR / 'E2' / 'outputs' / 'frozen_v3'`

**`PCAS`** = `RADAR / 'E1' / 'outputs' / 'pca_deep' / 'pcas_deep.joblib'`

**`OUT`** = `Path(__file__).resolve().parent.parent / 'whispy_model_occ' / 'models' / 'hier_late.joblib'`


## Functions

### `main()`

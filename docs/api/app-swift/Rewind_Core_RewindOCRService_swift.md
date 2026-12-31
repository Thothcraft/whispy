# `RewindOCRService.swift`

<small>`Rewind/Core/RewindOCRService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/RewindOCRService.swift)</small>

## struct `OCRTextBlock : Codable, Equatable, Sendable`

Represents a text block with its bounding box (in normalized coordinates 0-1)

### `screenRect(for imageSize: CGSize)`

Convert to screen coordinates for a given image size

## struct `OCRResult : Codable, Equatable, Sendable`

Complete OCR result with all text blocks

### `blocksContaining(_ query: String)`

Get all blocks that contain the search query (case-insensitive)

### `contextSnippet(for query: String, maxLength: Int = 150)`

Get context snippet around a search match

## class `VisionRequestCompletion <Value: Sendable>: @unchecked Sendable`

Owns exactly one terminal result across Vision's two completion paths.

`VNImageRequestHandler.perform` may synchronously throw after the request
callback has already fired (or a late callback may arrive after a throw).
Both paths therefore compete through this lock before touching Swift's
checked continuation. The losing path is an expected no-op, not a second
resume that traps the process.

### `complete(_ result: Result<Value, Error>)`

## actor `RewindOCRService`

Apple Vision-based OCR service for extracting text from screenshots

### `append(_ tag: String)`

### `shouldSkipOCR(for cgImage: CGImage)`

Check if a frame should skip OCR because it's perceptually identical to the previous frame.
Uses dHash with Hamming distance — small changes (cursor blink, spinners) produce
distance 1-4 and are skipped, while real content changes produce distance 10+ and trigger OCR.

### `extractTextWithBounds(from imageData: Data)`

Extract text with bounding boxes from JPEG image data using Apple Vision

### `extractText(from imageData: Data)`

Extract text from JPEG image data using Apple Vision

### `extractTextBatchWithBounds(from imageDatas: [Data]) async -> [(index: Int, result: Result<OCRResult, Error>)`

Process multiple images and return results with bounding boxes

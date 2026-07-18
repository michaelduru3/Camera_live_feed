# Camera Live Feed Pipeline 📷

A robust, fail-safe webcam initialization script built using Python and OpenCV.

## Features
* **Smart Backend Fallbacks:** Iterates through `CAP_DSHOW`, `CAP_MSMF`, and `CAP_ANY` to prevent Windows webcam driver initialization failures.
* **Hardware Warm-up:** Flushes 10 dummy frames to allow auto-exposure calibration.
* **Standard Deviation Check:** Uses `.std()` math filtering to detect and reject hidden infrared cameras or pitch-black broken video feeds.

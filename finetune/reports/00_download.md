# Step 0: Data download

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), licence CC BY 4.0.

## Archive

- `data/raw/ParlaMint-TR.tgz`, 297,184,431 bytes, already present before this step.
- MD5 `9b0f2d5588c689e648555957f2668ff1`, which matches the expected value.
- Extracted: `ParlaMint-TR.txt/` (814 MB, the plain-text + TSV version we use) and `ParlaMint-TR.TEI/` (604 MB, not used).

## Plain-text folder

- 1,335 sittings. Each has a `.txt`, a `-meta.tsv` and a `-meta-en.tsv`; none are missing.
- **Difference from the plan:** it expects about 1,341 sessions; this release has 1,335.

| Year | Sittings |
|---|---|
| 2011 | 56 |
| 2012 | 133 |
| 2013 | 132 |
| 2014 | 135 |
| 2015 | 85 |
| 2016 | 153 |
| 2017 | 118 |
| 2018 | 106 |
| 2019 | 104 |
| 2020 | 117 |
| 2021 | 104 |
| 2022 | 92 (test only) |

## Environment found

- GPU: RTX 4080 Laptop, 12,282 MiB, driver 591.44.
- Windows Python 3.13.7. WSL2 Ubuntu has Python 3.12.3 and sees the GPU, so training will run in WSL2 as the plan prefers.
- WSL2 has 15 GB RAM and 22 CPU threads.
- **Disk risk:** C: has only 47 GB free (95% used). The WSL disk image lives on C:, so it is bounded by the same 47 GB, even though WSL reports 944 GB. The model cache, checkpoints, a merged 16-bit model and the GGUF must all fit, which will be tight.

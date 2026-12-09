# STORM microscopy — evidence and illustration notes

## Personal work

- Individual TIPE project, September 2021–May 2022, documented in the user's project YAML and original presentation.
- User confirmed exchanges with researchers, experiments on site at both Institut Imagine and Institut Pasteur, and image processing for stochastic reconstructions.
- Imagine zebrafish experiments and the microtubule dataset are described separately: common sample provenance is not established.
- Presentation: 15,000-frame dataset, intensity/adaptive thresholding, region-area filtering, centroids, CSV export, Python raster reconstruction, and qualitative comparison.
- The MATLAB appendix uses `imbinarize`, `bwareafilt`, and `regionprops`. The Python appendix rasterizes coordinates to integer positions with NumPy, Pillow, and Matplotlib. It is not Gaussian PSF fitting or a calibrated subpixel reconstruction.
- No measured resolution improvement, fitted transition rates, or drift correction is attributed to the project. The lab's 30,000-frame reference is not used as a personal result.

## Figure provenance

- `microscope.jpg`: embedded photograph Im48, slide 23.
- `threshold.png` and `filtered-regions.png`: image-only crops of rendered slide 27. Poppler at 1500px page width: `(124,95,599,536)` and `(817,95,600,536)`.
- `conventional.png` and `reconstruction.png`: image-only crops of rendered slide 31. Poppler at 144dpi: `(231,350,777,871)` and `(1084,350,777,871)`.
- Rendering preserves PDF image orientation and appearance. Direct image extraction misdecoded the 16-bit grayscale reference and omitted display transforms. No generative enhancement or numerical result alteration was applied.
- `overlap.svg`, `sparse.svg`, `localized.svg`, `cover.svg`: conceptual figures generated with `python3 scripts/generate-microscopy-figures.py`, fixed seed. They are explicitly labeled as illustrations, not data.

## Mathematical explanation

The page introduces a pedagogical continuous-time two-state Markov model, with constant ON/OFF rates and negligible bleaching. Its stationary ON probability is `k_on / (k_on + k_off)`. Independent identical markers give a binomial count at an instantaneous snapshot, with mean `M p_on`. Camera exposure and real photophysics require extensions. This model was not estimated in the original work.

References:

- [Rust, Bates & Zhuang (2006), original STORM paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC2700296/).
- [Nino & Milstein (2021), dynamic range of single-molecule localization microscopy](https://pmc.ncbi.nlm.nih.gov/articles/PMC8511164/).
- [Imagine's research mission](https://www.institutimagine.org/en/understanding-and-treating-genetic-diseases-51).
- [Institut Pasteur, Paris](https://research.pasteur.fr/fr/network/institut-pasteur-paris-france/).

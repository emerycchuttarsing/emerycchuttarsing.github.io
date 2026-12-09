---
title: 'STORM Microscopy & Image Reconstruction'
displayTitle: 'STORM Microscopy & Image Reconstruction'
summary: 'An individual research project connecting fluorescence microscopy and scientific computing, with Institut Imagine and Institut Pasteur in Paris, in support of research on childhood genetic diseases.'
order: 8
featured: false
categories: ['Scientific imaging', 'Stochastic processes']
technologies: ['MATLAB', 'Python / NumPy', 'Matplotlib', 'Pillow']
editorialStatus: 'reviewed'
poster:
  src: /media/microscopy/cover.svg
  alt: 'Illustration of blurred fluorescent filaments resolving into individual localizations, with Institut Imagine and Institut Pasteur named below.'
  caption: 'Conceptual illustration of sparse fluorescence localization; not an experimental measurement.'
accent: '#9fc5b0'
context: 'Institut Imagine & Institut Pasteur, Paris · Sep 2021–May 2022'
role: 'Individual TIPE project · Experiments with research teams'
contributions:
  - 'Exchanged with researchers and carried out on-site fluorescence microscopy experiments.'
  - 'Built a MATLAB/Python workflow for filtering, localization and reconstruction from a 15,000-frame microscopy dataset.'
  - 'Compared reconstructed microtubule structures with conventional fluorescence and examined experimental limitations.'
workflow:
  - title: 'Isolate fluorescent spots'
    description: 'Apply adaptive thresholding and connected-component area filtering.'
  - title: 'Estimate their positions'
    description: 'Compute region centroids in MATLAB and export coordinates.'
  - title: 'Reconstruct the structure'
    description: 'Render the coordinates in Python and assess the resulting image.'
---

## What this project taught me

A useful reconstruction starts with understanding **how the data was generated**. This project linked optics and stochastic activation to practical data work: segmenting noisy images, extracting spatial coordinates, moving data between MATLAB and Python, and checking what a visualization can actually support.

<details class="microscopy-evidence">
  <summary>Implementation details & evidence</summary>
  <p>The presentation documents a 15,000-frame dataset and shows MATLAB calls to <code>imbinarize</code>, <code>bwareafilt</code> and <code>regionprops</code>. Its Python appendix places exported centroids on an integer grid using NumPy and renders it with Pillow and Matplotlib. It uses binary-region centroids rather than a fitted optical point-spread function. Integer rasterization limits the displayed precision.</p>
  <p>The before/after images below the pipeline are extracted from the rendered presentation, preserving its image orientation and proportions. They support a qualitative comparison; the project does not report calibrated localization errors or a measured resolution gain. The laboratory’s separate 30,000-frame reference is not presented as my result.</p>
  <p>The blinking model and schematic figures on this page explain the physical principle. Transition rates were not fitted in the original project. The zebrafish experiments at Imagine and the microtubule reconstruction dataset are described separately because their sample provenance is not established as the same.</p>
</details>

<p class="microscopy-sources"><a href="/reports/microscopy/tipe-presentation.pdf">Original TIPE presentation & code appendix ↗</a> · 2022 · PDF</p>

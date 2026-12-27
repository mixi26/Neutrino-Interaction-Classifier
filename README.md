# Neutrino Interaction Classifier

Picking out muon-neutrino charged-current (ν<sub>μ</sub> CC) events from two 100 × 80 pixel views of simulated interactions in a [NOvA](https://novaexperiment.fnal.gov/)-like detector.

![Example events](figures/events.png)

A ν<sub>μ</sub> CC event produces a muon, which leaves a long, thin track, though in messy deep inelastic events it can be hard to spot. Most of the background has no muon. The events above are of typical length for their type.

## Results

Tested on 83,554 events from files that were never used in training or model selection:

| Model | Balanced accuracy | CC kept | Background rejected | Parameters |
|---|---|---|---|---|
| Always guess CC | 50.0% | 100% | 0% | – |
| Boosted trees, 8 simple features per view | 82.4% | 73.0% | 91.9% | – |
| Small two-branch CNN (`base`) | 82.6% | 73.7% | 91.6% | 20,482 |
| Same, with Gaussian noise layers (chosen on validation data) | 82.8% | 72.9% | 92.6% | 20,482 |
| Larger inception network, based on Aurisano et al. | 82.1% | 72.1% | 92.0% | 194,062 |
| **Chosen model, three runs averaged** | **83.4%** | **73.3%** | **93.4%** | 3 × 20,482 |

Selecting events with the final model raises purity from 88.4% to 98.8% on this sample. CNN rows are averages over three random starts.

## What I learned

**1. A bug that looked like overfitting.** In the first version, training accuracy rose while validation accuracy bounced around, often at 50%. The network was erratic on its own training images too, whenever it was in prediction mode. The inputs were so small (variance about 4 × 10⁻⁶) that batch normalisation's safety constant (10⁻³) swamped them. Using log brightness and faster-updating running averages fixed it.

![Before and after the fix](figures/fix.png)

**2. Simple features do almost as well.** Track length, brightness and similar quantities get within about one percentage point of the best CNN result. The larger network did no better than the small one.

**3. The failures make physical sense.** What matters most is how much energy the muon carries. About 97% of CC events are kept when the muon takes nearly all of it, but only about 13% when it takes less than a tenth, because those events really do look like background.

![Performance against energy](figures/energy.png)

## Run it

With [uv](https://docs.astral.sh/uv/):

```bash
uv sync
uv run jupyter lab neutrino_classifier.ipynb
```

The data came from a UCL course and is no longer online, so it is not included. The notebook is saved with all its outputs, so you can read the full results without running anything. If you do have the data, put the `.h5` files in `data/nova/` first

## Limitations

This is simulation only, and purity depends on the mix of events in this sample. Training used about 40,000 of the 2.8 million events available. The Aurisano-style network is a cut-down version, so this is not a test of the published one.

## Background

This began as coursework for PHAS0056 Practical Machine Learning for Physicists at UCL (2025), with data provided by the module. I rebuilt it in December 2026 to find out why the original did not fully work as I had intended, and to further push what I could do with my model.

Reference: A. Aurisano et al., *A convolutional neural network neutrino event classifier*, JINST 11 (2016) P09001.

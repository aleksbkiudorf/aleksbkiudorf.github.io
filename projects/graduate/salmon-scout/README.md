# Salmon Scout: BC Salmon Classifier

Salmon Scout is a proof-of-concept image classifier for seven salmonid categories: Atlantic, Chinook, Chum, Coho, Pink, Sockeye, and Steelhead. I compared fourteen transfer-learning configurations before selecting a fine-tuned ResNet-50 and presenting its top-three predictions through a Streamlit interface.

**Live demo:** [salmonclassifier.streamlit.app](https://salmonclassifier.streamlit.app/)

## Code and outputs

- [`salmon_classifier.ipynb`](salmon_classifier.ipynb) contains the modelling workflow, controlled model comparisons, metrics, learning curves, confusion matrix, interpretation, and saved analytical outputs.
- [`streamlit_app.py`](streamlit_app.py) contains the interface code.
- [`requirements.txt`](requirements.txt) lists the Python dependencies.

The public notebook intentionally omits outputs that display source or external-evaluation photographs. The image data, labels, source and audit records, experiment checkpoints, and final model weights are not redistributed.

## Method

- Built a traceable 700-image dataset across seven classes, then split it into training, validation, and test sets.
- Fine-tuned ImageNet-pretrained ResNet models while changing one modelling decision at a time across configurations A–N.
- Selected checkpoints using validation performance and evaluated the reserved 140-image test set only after model selection.
- Tested the selected model on thirteen external catch photographs to examine performance outside the curated dataset.

## Main result

The selected ResNet-50 reached 78.57% test accuracy, 78.27% weighted F1, and 95.00% top-three accuracy. On the thirteen external photographs, only two top-one predictions were correct, although the correct species appeared in the top three for eight images. That gap was the clearest evidence that the model did not yet generalize reliably to real catch photographs.

## Limitations and use

Background, image quality, life stage, and dataset construction strongly affect performance. Salmon Scout is an experimental identification aid, not a definitive biological identification and not a basis for legal retention decisions.

Reproducing training requires a separately licensed image dataset in the folder structure expected by the notebook. Running the interface locally also requires trained Model J weights, which are intentionally not included here.

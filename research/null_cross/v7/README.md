# How Much of a Universe Can We Hear?

**Five Spheres VII · Structure growth, matter perturbations and the acoustic ruler · Working paper 7.0 · Albert Tan Sin Hon · 28 December 2026**

[Read the 34-page paper](Five_Spheres_VII.pdf) · [Download the offline laboratory](Five_Spheres_VII_Lab.html) · [Research record](record.md) · [Source register](sources.md) · [Series archive](https://doi.org/10.5281/zenodo.25683498)

Suppose two universes disagree about whether expansion accelerates today. Can an observer who has already measured five distances resolve the dispute by watching structure grow and calculating the sound horizon twice?

* **For the earlier pair, yes.** Section 27 proves an ordering under the illustrative opacity. The numerical difference is about eight parts in a hundred billion of one ruler. There is no claim that the difference is observable.
* **For every admissible pair, no.** Fix the finite list in section 4 first. With an unrestricted number of cold Maxwell components, there are positive mixtures with equal readings, vacuum fraction, abundance, drag redshift and sound horizon but opposite signs. The common values are outputs. The sign gap can be extremely small.
* **For the ideal angular experiments, the sign is determined.** A nonzero angular tail over a redshift interval at one fixed momentum suffices. With the stated initialisation even one snapshot can suffice if it includes arbitrarily high orders across a suitable infinite set of momenta. Sections 24 to 29 distinguish uniqueness, finite resolution at a fixed gap and numerical stability.

The sharp population count in sections 19 to 23 concerns a separate two-tracer experiment with transverse ratios. The paper starts perturbations at a finite epoch and prescribes a common ionisation history. A relic production law, self-consistent recombination, the observed clustering peak and the full sky likelihood are outside these results.

## Reproduction

Download the research archive and work in the directory containing this file. The HTML experiments run locally in a browser without a connection. The first command below verifies the original files before any regeneration. The Python scripts were run with Python 3.12.16. Use a fresh virtual environment.

```sh
sha256sum -c SHA256SUMS
python -m pip install -r requirements.txt
python -B certificate.py
python -B clocks.py
python -B ruler.py
python -B paired.py
python -B figures.py
pdflatex -no-shell-escape -halt-on-error Five_Spheres_VII.tex
pdflatex -no-shell-escape -halt-on-error Five_Spheres_VII.tex
```

Use TeX Live with the packages listed in [style.tex](style.tex). Compare standard output with [certificate.txt](certificate.txt), [clocks.txt](clocks.txt), [ruler.txt](ruler.txt) and [paired.txt](paired.txt). The plots use the included paired.txt. Run with assertions enabled. Numerical last digits and PDF metadata may vary. The rational checks cover specified inequalities. No script verifies the entire analytical proof or constructs the general finite-record pair.

[Previous paper](https://doi.org/10.5281/zenodo.25703000) · [Research question](https://github.com/Albertito-AI/atlas-open-mathematics/issues/40) · [Author](https://orcid.org/0009-0001-8996-7933)

Original text and illustrations are under [CC BY 4.0](LICENSE-CONTENT.md). Code is under [MIT](LICENSE). Third-party materials retain their original rights. OpenAI Codex assisted with mathematical work, source comparison, writing, calculations, illustrations and adversarial review. External refereeing and priority assessment remain open.

# Master of Science in Data Science

Course work for the online **MS in Data Science** from the University of Colorado Boulder, delivered on Coursera ([program page](https://www.colorado.edu/program/data-science/coursera)).

This repo holds notes, problem sets, notebooks and course files. Claude is used mostly to build **study materials** (summaries, practice problems, flashcards, worked examples) from them.

## The program

- 30 credits, non-thesis, College of Engineering & Applied Science (Applied Math, Computer Science, Information Science).
- 21 core credits and 9 elective credits. Courses are mostly 1 credit each (Databases is 2).
- Performance-based admission: pass one 3-course pathway with a 3.0 GPA or better (C or better in each course).
- Eight-week sessions, six per year. Proctored exams in at least DTSA 5003.
- Grades are letter grades on a 4.0 scale. All courses must be done within 8 years.

| Part                                         | Credits | Courses                                                                                                                                                                                              |
| -------------------------------------------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Core: Data Structures & Algorithms (pathway) | 3       | DTSA 5501 Algorithms for Searching, Sorting & Indexing; 5502 Trees & Graphs: Basics; 5503 Dynamic Programming, Greedy Algorithms                                                                     |
| Core: Statistical Inference (pathway)        | 3       | DTSA 5001 Probability Theory: Applications for Data Science; 5002 Statistical Inference for Estimation in Data Science; 5003 Statistical Inference & Hypothesis Testing in Data Science Applications |
| Core: Vital Skills for Data Scientists       | 4       | DTSA 5301 Data Science as a Field; 5302 Cybersecurity for Data Science; 5303 Ethical Issues in Data Science; 5304 Visualization Fundamentals                                                         |
| Core: Data Mining Foundations & Practice     | 3       | DTSA 5504 Data Mining Pipeline; 5505 Data Mining Methods; 5506 Data Mining Projects                                                                                                                  |
| Core: Statistical Modeling for Data Science  | 3       | DTSA 5011 Modern Regression Analysis in R; 5012 ANOVA Experimental Design; 5013 Generalized Linear Models & Nonparametric Regression                                                                 |
| Core: Machine Learning                       | 3       | DTSA 5509 Intro to Machine Learning: Supervised Learning; 5510 Unsupervised Algorithms in Machine Learning; 5511 Introduction to Deep Learning                                                       |
| Core: Databases                              | 2       | DTSA 5733 Relational Database Design; 5734 The Structured Query Language (SQL)                                                                                                                       |
| Electives                                    | 9       | At least 3 must be DTSA-prefix courses (see below)                                                                                                                                                   |

Source PDFs are in [`curriculum/`](curriculum/): the two recommended learner journeys (computer science and statistics). They list the same courses and differ only in which pathway comes first.

Core totals 21 credits. The 2026-27 "MS-DS + AI Certificate" plan from CU Boulder shows both pathways counting toward the degree, so you do both. Admission only needs one.

Elective options in that plan: Natural Language Processing (under development) plus up to 6 outside CSCA electives, and AI Certificate courses (AI Ethics, Autonomous Systems, Robotics with Webots, Generative AI, Artificial Intelligence, Reinforcement Learning). Outside electives go through the "outside electives" survey emailed near the end of each session. Declare each credential with the Program Action Form in Buff Portal.

The electives list for the plain MS-DS (no AI Certificate) isn't in the sources used here. Check the Student Handbook or catalog.

## Our track

MS-DS plus the AI Graduate Certificate (30 credits). The AI elective candidates are Generative AI, Artificial Intelligence, Reinforcement Learning and AI Ethics. The PDF requires 1 full specialization plus 3 credits from AI Ethics, so not all of them will fit. Final choice still to be made.

## Layout

```
01-data-structures-and-algorithms/   # CS pathway
  01-algorithms-for-searching-sorting-and-indexing/
  02-trees-and-graphs/
  03-dynamic-programming/
02-statistical-inference/            # Statistics pathway
  01-probability-foundations/
  02-statistical-estimation/
  03-statistical-inference-hypothesis-testing/
```

Each course folder has a `module-NN/` directory per week (Jupyter notebooks, PDFs, data) and the course notes PDF. New courses follow the same `NN-course-name/module-NN/` pattern.

## Dependencies and setup

The notebooks run in Jupyter. The data structures notebooks use a Python kernel. The statistical inference notebooks (for example `02-statistical-inference/01-probability-foundations/module-01/descriptive-and-axioms.ipynb`) use an **R** kernel (`ir`).

### Python

Needs Python 3.10 or newer. The pinned packages are in [`requirements.txt`](requirements.txt): numpy, scipy, matplotlib, opencv-python, ipykernel, nbconvert/nbformat and black.

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m ipykernel install --user --name ms-ds --display-name "Python (ms-ds)"
```

Then pick the `Python (ms-ds)` kernel in VS Code or Jupyter. `requirements.txt` has no Jupyter front end (`jupyterlab` or `notebook`), so install one if you want to run Jupyter in the browser: `pip install jupyterlab`.

### R (statistical inference notebooks)

Install R from your package manager (on Debian: `sudo apt install r-base`) or from [CRAN](https://cran.r-project.org/). Then register the R kernel from inside R:

```r
install.packages("IRkernel")
IRkernel::installspec()   # add user = FALSE to install system-wide
```

Check that both kernels show up with `jupyter kernelspec list`. You should see `ir` next to the Python kernel. The notebooks so far use only base R (`sample`, `table`, `plot`), so no other R packages are needed. If a later notebook needs more, install them with `install.packages()` and add them to this list.

## Tooling

- Python in a local `.venv` (not committed).
- Spec Kit (`.specify/`) and Claude Code (`.claude/`) are local only and git-ignored.

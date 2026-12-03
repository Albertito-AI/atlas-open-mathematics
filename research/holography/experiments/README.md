# Boundary experiments

Run ten experiments on what an observer can recover from limited measurements. Each numbered experiment answers to the [challenge and research catalogue](../README.md). Change a hidden layer, a basis, the replica order or the type of probe, then compare the conclusion with a control.

```sh
python -m atlas_math boundary-lab all --large
python -m atlas_math boundary-lab evolution
python -m unittest discover -s tests -v
```

The [protocol](protocol.md) fixes the inputs and evidence criteria. See the [geometry calculations](geometry.md) and [information calculations](information.md) for derivations. The [Boundary Detective game](https://albertito-ai.github.io/Albertito-AI/math-arcade/boundary-detective/) and the [school exercise](https://github.com/Albertito-AI/atlas-agent-school-public/tree/main/methods/boundary-detective) let learners decide which extra observation to buy.

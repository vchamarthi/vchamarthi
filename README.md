# Hi, I'm Gireesh. I work on every floor.

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/tower-dark.svg">
  <img src="assets/tower-light.svg" width="100%" alt="A pixel art tower with GIREESH on the roof. A smiling pixel face rides the lift past five floors: hardware in the basement, then GPUs, math, shipping, and AI agents at the top.">
</picture>
</p>

I started in the basement, with device drivers and file systems. These days I'm mostly upstairs, making Python's math libraries faster and finding out whether AI agents really do what they promise. I like tools that are repeatable, easy to inspect, and useful outside the demo.

### <img src="assets/floor-4.svg" width="36" align="absmiddle" alt=""> Top floor: AI agents

- **[Bugboo](https://github.com/bugboofactory/bugboo)** turns a GitHub issue into a reviewed pull request and leaves the last word to you. It hasn't launched yet.
- **[dokimi](https://github.com/intel/dokimi)** shows whether your docs and skills really help an AI agent. I'm one of its main contributors.
- **[repoevals](https://github.com/vchamarthi/repoevals)** tests coding agents on your own code, with tests they never see.
- **[Sir Patchington](https://github.com/vchamarthi/sir-patchington)** is my experiment in reviewing and repairing pull requests, top hat included.
- **[Intel's agent skills](https://github.com/intel/skills)** teach coding agents to use Intel hardware well. I work on the installer and the checks.

### <img src="assets/floor-3.svg" width="36" align="absmiddle" alt=""> Third floor: shipping

- Speed tests that catch slowdowns in [mkl_fft](https://github.com/IntelPython/mkl_fft/pull/310), [mkl_umath](https://github.com/IntelPython/mkl_umath/pull/209), [mkl_random](https://github.com/IntelPython/mkl_random/pull/184) and [dpctl](https://github.com/IntelPython/dpctl/pull/2378).
- Conda packages, [Windows builds](https://github.com/IntelPython/mkl_umath/pull/265), and [release checks](https://github.com/intel/dokimi/pull/1900) that run before anything goes out.
- A lot of code review. In 2026 I reviewed nearly three pull requests for every one of mine that was merged.

### <img src="assets/floor-2.svg" width="36" align="absmiddle" alt=""> Second floor: math

- NumPy's Fourier transforms, random numbers and math functions, running on Intel's math library: [mkl_fft](https://github.com/IntelPython/mkl_fft), [mkl_random](https://github.com/IntelPython/mkl_random) and [mkl_umath](https://github.com/IntelPython/mkl_umath).
- Some random draws are now [45 times faster](https://github.com/IntelPython/mkl_random/pull/171), and three libraries run on [Python without the GIL](https://github.com/IntelPython/mkl_fft/pull/357).
- A [guide to faster NumPy](https://github.com/intel/optimization-zone/tree/main/software/numpy), for anyone who'd rather not read the source.

### <img src="assets/floor-1.svg" width="36" align="absmiddle" alt=""> First floor: GPUs

- [dpnp](https://github.com/IntelPython/dpnp) and [dpctl](https://github.com/IntelPython/dpctl) let NumPy-style Python run on GPUs. I measure them and work on making them faster.

### <img src="assets/floor-0.svg" width="36" align="absmiddle" alt=""> Basement: where I started

- Linux device drivers, embedded systems, a processor simulator, and a file system that keeps going when a server dies.

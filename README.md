# LDOS without bins (`BIN_MESH -1 -1`) in CP2K

Inputs, results and scripts for a CP2K pull request that corrects the local density of states (LDOS, resolved in x and y, integrated over z) without bins: one file per point of the SCF grid.

![hBN](hBN.png)

Monolayer hBN, periodic in x and y, 8×8 cell, two neighbouring C atoms in place of B and N. PBE, TZVP-MOLOPT-PBE-GTH basis sets, GTH-PBE pseudopotentials, SCF at the Γ point only. The structure was not relaxed, and the basis sets have no diffuse functions: the calculations test the positions of the LDOS and are no converged electronic structure. The figure shows the LDOS at the energy of the occupied state at the C atoms.

| Run | `BIN_MESH` | CP2K | MPI processes |
|---|---|---|---|
| `reference` | 27 27 | current CP2K master | 4 |
| `before_4` | -1 -1 | current CP2K master | 4 |
| `before_1` | -1 -1 | current CP2K master | 1 |
| `pr_4` | -1 -1 | pull request | 4 |
| `pr_1` | -1 -1 | pull request | 1 |

- Current CP2K master: 31 December 2026, commit 078098e758.
- In each folder: `input.inp` and `run.out.gz`. `results/<run>.npz`: positions (from the file names), energies and LDOS of all LDOS files of the run, made with `maps.py`; the LDOS files themselves (up to 72 900 per run) are not included. File names with asterisks instead of a coordinate (9.995 Å in the current CP2K master) are read as 9.995 Å.
- `plot.py` draws the figure and prints the number of files and the position of the maximum. With one process, the current CP2K master writes all files, but the maximum is half a cell away from the C atoms.
- `pull_request.diff`: the change. The runs start from a converged wavefunction, which is not included; set `SCF_GUESS ATOMIC` to start without it.

User names, computer names and folder names were removed from the outputs.

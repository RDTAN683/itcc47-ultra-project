# Adventure

This is our BSIT-2Dx final project. The explorer plans a route to the exit and collects artifacts when they improve the final score. Our team is listed in [GROUP.txt](GROUP.txt).

BSIT-2Dx - Group E
- Benito, Lee
- Gumapac, Jeliane
- Naparan, Kopi
- Tan, Rodge
- Uayan, Jethro

## Run on Windows x64

1. Clone or download the full repo to a short, writable path such as `C:\Projects\itcc47-ultra-project`.
2. Double-click `SETUP.cmd` and wait for **Setup complete**.
3. Double-click `START.cmd`, choose a scenario, and click **Run solution**.

The repo includes the offline Windows runtime and assets. Keep the `.setup-payload` folder with the rest of the project. You can also use `run-adventure.cmd` to set up and start the game in one step.

The group's code is in `src/student`. To check all six project components from PowerShell without opening the game, run:

```powershell
.\run-adventure.cmd --check
```

## How scoring works

Collecting an artifact uses one turn. The explorer weighs its value against the extra cost of picking it up. It can pass through the exit tile and return later if the detour earns more points within the turn limit.

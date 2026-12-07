# Adventure

This is our BSIT-2Dx final project. The explorer plans a route to the exit and collects artifacts when they improve the final score. Our team is listed in [GROUP.txt](GROUP.txt).

## Run on Windows

1. Clone this repo.
2. Extract the full course copy of `Adventure-Student.zip` into a folder named `.workbench` inside the repo. Check that `.workbench/SETUP.cmd` and `.workbench/.setup-payload` are both there.
3. Double-click `run-adventure.cmd`. The first run sets up the workbench. Choose a scenario and click **Run solution**.

Make changes in `src/student` in the repo. Run the launcher again to copy those changes into the local workbench.

If setup was interrupted, run the launcher again to retry. To check the six project components from PowerShell without opening the game, run this from the repo folder after extracting the ZIP:

```powershell
.\run-adventure.cmd --check
```

## How scoring works

Collecting an artifact uses one turn. The explorer weighs its value against the extra cost of picking it up. It can pass through the exit tile and return later if the detour earns more points within the turn limit.

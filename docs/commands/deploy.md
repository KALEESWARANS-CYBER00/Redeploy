# deploy command

The `deploy` command executes the deployment pipeline for a registered project.

## Usage
```bash
redeploy deploy <name> [options]
```

## Arguments
- `name`: The name of the deployment to execute.

## Pipeline Steps
1. **Git Pull**: Updates the project from the remote repository (if applicable).
2. **Build**: Runs the `build_command`.
3. **Deploy**: Runs the `deploy_command`.

## Options
- `--skip-git`: Skip the git update step.
- `--no-build`: Skip the build command.
- `--no-deploy`: Skip the deployment command.

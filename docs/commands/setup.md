# setup command

The `setup` command registers a new project for deployment.

## Usage
```bash
redeploy setup [name] [options]
```

## Arguments
- `name`: (Optional) A unique name for the deployment.

## Options
- `--path`: Local directory path of the project.
- `--git`: Git remote URL (if you want Redeploy to clone or track a repo).
- `--branch`: Git branch to track (default: `main`).
- `--build`: Command to run during the build phase.
- `--deploy`: Command to run during the deploy phase.
- `--provider`: A tag to categorize this deployment (e.g., `netlify`, `vercel`).

## Interactive Mode
If you run `redeploy setup` without arguments, it will prompt you for all necessary information.

# Redeploy 🚀

**Redeploy** is a cross-platform, GitOps-native deployment automation CLI. It allows you to define, build, and deploy projects with a single command, making local development and CI/CD pipelines seamless.

## Features

- 🌍 **Cross-Platform**: Works on Linux, macOS, and Windows.
- 📦 **GitOps Ready**: Built-in support for Git operations.
- 🛠 **Customizable**: Define custom build and deploy commands.
- 🤖 **CI-Friendly**: Designed to work in GitHub Actions, GitLab CI, and more.
- 💅 **Rich UX**: Professional CLI with animated feedback and clear status reporting.

## Installation

```bash
pip install redeploy
```

## Quick Start

### 1. Setup a deployment
```bash
redeploy setup my-app \
  --path ./projects/my-app \
  --git https://github.com/user/my-app.git \
  --build "npm run build" \
  --deploy "vercel --prod"
```

### 2. Deploy it
```bash
redeploy deploy my-app
```

### 3. List deployments
```bash
redeploy list
```

## CLI Usage

```text
usage: redeploy [-h] [-q] [-v] {setup,deploy,list,remove} ...

Redeploy — Cross-platform, GitOps-ready deployment automation tool.

positional arguments:
  {setup,deploy,list,remove}
    setup               Register a new deployment.
    deploy              Run deployment pipeline.
    list                List all registered deployments.
    remove              Remove a deployment registration.

options:
  -h, --help            show this help message and exit
  -q, --quiet           Suppress banner and non-essential output.
  -v, --version         show program's version number and exit
```

## CI/CD Integration

Redeploy is designed to be used in CI environments. Use the `-q` (quiet) flag to suppress the banner.

### GitHub Actions Example
```yaml
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install Redeploy
        run: pip install redeploy
      - name: Deploy
        run: redeploy -q deploy my-app
```

## License
MIT

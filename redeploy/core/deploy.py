import os
from .config import get_deployment, list_deployments, remove_deployment
from .gitops import checkout_and_pull
from .executor import run

def execute_pipeline(name, skip_git=False, run_build=True, run_deploy=True):
    cfg = get_deployment(name)
    if not cfg:
        print(f"Error: Deployment '{name}' not found.")
        return False

    print(f"\n--- Starting Pipeline for: {name} ---")
    
    if not skip_git and cfg.get("git") or os.path.exists(os.path.join(cfg['path'], '.git')):
        print("\n[STEP 1/3] Updating repository...")
        if not checkout_and_pull(cfg['path'], cfg.get('branch', 'main')):
            print("Git update failed. Continuing anyway...")

    if run_build and cfg.get("build_command"):
        print(f"\n[STEP 2/3] Building: {cfg['build_command']}")
        exit_code = run(cfg['build_command'], cwd=cfg['path'])
        if exit_code != 0:
            print(f"Build failed with exit code {exit_code}")
            return False
    elif run_build:
        print("\n[STEP 2/3] No build command defined. Skipping.")

    if run_deploy and cfg.get("deploy_command"):
        print(f"\n[STEP 3/3] Deploying: {cfg['deploy_command']}")
        exit_code = run(cfg['deploy_command'], cwd=cfg['path'])
        if exit_code != 0:
            print(f"Deployment failed with exit code {exit_code}")
            return False
    elif run_deploy:
        print("\n[STEP 3/3] No deployment command defined. Skipping.")

    print(f"\n--- {name} Deployed Successfully! ---\n")
    return True

def list_all():
    names = list_deployments()
    if not names:
        print("No deployments registered.")
        return
    print("Registered Deployments:")
    for name in names:
        cfg = get_deployment(name)
        print(f" - {name} ({cfg['path']})")

def remove(name):
    if remove_deployment(name):
        print(f"Removed deployment: {name}")
    else:
        print(f"Error: Deployment '{name}' not found.")

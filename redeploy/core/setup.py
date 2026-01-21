import os
from .config import update_deployment, get_deployment
from .gitops import ensure_repo

def register_deployment(args):
    name = getattr(args, 'name', None)
    path = getattr(args, 'path', None)
    
    if not name or not path:
        return interactive_setup(args)

    return _save_deployment(
        name=name,
        path=os.path.abspath(path),
        git=getattr(args, 'git', ""),
        branch=getattr(args, 'branch', "main"),
        build=getattr(args, 'build', ""),
        deploy=getattr(args, 'deploy', ""),
        provider=getattr(args, 'provider', "custom")
    )

def interactive_setup(args):
    print("\n--- Interactive Setup ---")
    
    name = getattr(args, 'name', None)
    while not name:
        name = input("Enter a unique name for this deployment: ").strip()
    
    path = getattr(args, 'path', None)
    while not path:
        default_path = os.getcwd()
        path_input = input(f"Enter local path [default: {default_path}]: ").strip()
        path = path_input if path_input else default_path
    
    path = os.path.abspath(path)

    git = getattr(args, 'git', None) or input("Git Remote URL (optional): ").strip()
    branch = getattr(args, 'branch', "main")
    if branch == "main":
        branch_input = input("Git Branch [default: main]: ").strip()
        branch = branch_input if branch_input else "main"

    build = getattr(args, 'build', None) or input("Build Command (e.g., 'npm run build'): ").strip()
    deploy = getattr(args, 'deploy', None) or input("Deploy Command (e.g., 'vercel --prod'): ").strip()
    provider = getattr(args, 'provider', "custom")
    if provider == "custom":
        provider_input = input("Provider Tag [default: custom]: ").strip()
        provider = provider_input if provider_input else "custom"

    return _save_deployment(name, path, git, branch, build, deploy, provider)

def _save_deployment(name, path, git, branch, build, deploy, provider):
    if not os.path.exists(path):
        if git:
            try:
                ensure_repo(path, git)
            except Exception as e:
                print(f"Failed to initialize directory: {e}")
                return False
        else:
            print(f"Error: Path {path} does not exist.")
            return False

    data = {
        "path": path,
        "git": git,
        "branch": branch,
        "build_command": build,
        "deploy_command": deploy,
        "provider": provider
    }
    
    update_deployment(name, data)
    print(f"\n[✔] Successfully registered deployment: {name}")
    return True

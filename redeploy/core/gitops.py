from git import Repo, exc
import os

def ensure_repo(path, git_url=None):
    if not os.path.exists(path):
        if git_url:
            print(f"Cloning {git_url} into {path}...")
            return Repo.clone_from(git_url, path)
        else:
            raise ValueError(f"Path {path} does not exist and no git_url provided.")
    
    try:
        return Repo(path)
    except exc.InvalidGitRepositoryError:
        if git_url:
            print(f"Path {path} is not a git repo. Initializing and adding remote...")
            repo = Repo.init(path)
            origin = repo.create_remote('origin', git_url)
            return repo
        else:
            return None

def checkout_and_pull(path, branch="main"):
    repo = ensure_repo(path)
    if not repo:
        print(f"Skipping git pull: {path} is not a git repository.")
        return False

    try:
        print(f"Switching to branch: {branch}")
        repo.git.checkout(branch)
        
        origin = repo.remotes.origin
        if origin.exists():
            print(f"Pulling latest changes from origin/{branch}...")
            origin.pull()
        return True
    except Exception as e:
        print(f"Git operation failed: {e}")
        return False

def is_dirty(path):
    repo = ensure_repo(path)
    if not repo:
        return False
    return repo.is_dirty()

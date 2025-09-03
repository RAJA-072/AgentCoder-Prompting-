import os
import tempfile
import git

def process_repository(repo_url):
    try:
        # Clone the repository into a temporary directory
        with tempfile.TemporaryDirectory() as temp_dir:
            git.Repo.clone_from(repo_url, temp_dir)

            # Collect important files
            important_extensions = {'.py', '.json', '.html', '.css', '.md', '.ipynb'}
            merged_text = ""
            found_files = 0

            for root, _, files in os.walk(temp_dir):
                for file in files:
                    if any(file.endswith(ext) for ext in important_extensions):
                        found_files += 1
                        file_path = os.path.join(root, file)
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            merged_text += f"\n\n{f.read()}"

            if not merged_text:
                return "No important files (.py, .json, .html, .css, .md, .ipynb) found in the repository."

            return merged_text

    except Exception as e:
        raise RuntimeError(f"Error processing repository: {str(e)}")

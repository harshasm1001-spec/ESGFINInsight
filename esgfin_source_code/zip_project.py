import os
import zipfile

def zip_directory(folder_path, zip_path, exclude_dirs):
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(folder_path):
            # Modifying dirs in-place to skip excluded directories
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, folder_path)
                zipf.write(file_path, arcname)

if __name__ == '__main__':
    project_root = r"c:\Users\Gunav_S\Downloads\Chethan project\ESGFIN"
    
    # 1. Zip the built frontend for direct Netlify drag-and-drop
    frontend_dist = os.path.join(project_root, "frontend", "dist")
    if os.path.exists(frontend_dist):
        zip_directory(frontend_dist, os.path.join(project_root, "netlify_deploy.zip"), [])
        print("Created netlify_deploy.zip")
        
    # 2. Zip the entire source code for safekeeping/Github
    exclude = ['.venv', 'node_modules', 'dist', '__pycache__', '.git']
    zip_directory(project_root, os.path.join(project_root, "esgfin_source_code.zip"), exclude)
    print("Created esgfin_source_code.zip")

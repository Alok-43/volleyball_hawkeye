"""
Remove unnecessary files and keep only essential outputs.
"""
import os
import glob

def cleanup():
    """Remove temporary and unnecessary files."""
    print("=" * 60)
    print("CLEANUP - Removing unnecessary files")
    print("=" * 60)
    
    files_to_remove = []
    
    # Remove test files
    test_files = [
        'output/Video1_test.mp4',
        'output/sample_frame.jpg',
        'test_setup.py',
        'test_video.py',
        'quick_test.py',
        'show_results.py',
        'run_test.py',
        'process_all.py',
        'cleanup.py',
        'VERIFICATION.md'
    ]
    
    # Remove any .pyc files
    pyc_files = glob.glob('**/*.pyc', recursive=True)
    files_to_remove.extend(pyc_files)
    
    # Remove __pycache__ directories
    import shutil
    pycache_dirs = glob.glob('**/__pycache__', recursive=True)
    
    print("\nFiles to remove:")
    for file_path in test_files:
        if os.path.exists(file_path):
            files_to_remove.append(file_path)
            print(f"  - {file_path}")
    
    for file_path in pyc_files:
        print(f"  - {file_path}")
    
    for dir_path in pycache_dirs:
        print(f"  - {dir_path}/")
    
    if not files_to_remove and not pycache_dirs:
        print("  (No unnecessary files found)")
        return
    
    # Confirm and remove
    print(f"\nRemoving {len(files_to_remove)} files and {len(pycache_dirs)} directories...")
    
    removed_count = 0
    for file_path in files_to_remove:
        try:
            os.remove(file_path)
            removed_count += 1
        except Exception as e:
            print(f"  [WARNING] Could not remove {file_path}: {e}")
    
    for dir_path in pycache_dirs:
        try:
            shutil.rmtree(dir_path)
            removed_count += 1
        except Exception as e:
            print(f"  [WARNING] Could not remove {dir_path}: {e}")
    
    print(f"\n[SUCCESS] Removed {removed_count} items")
    print("=" * 60)

if __name__ == '__main__':
    cleanup()


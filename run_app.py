#!/usr/bin/env python3
"""
Run script for Smart AI Resume Analyzer
This script handles Chrome/chromedriver setup and starts the application
"""

import os
import sys
import subprocess
import platform
import importlib

def _running_in_streamlit():
    """Detect whether this script is being executed via `streamlit run`."""
    try:
        scriptrunner = importlib.import_module("streamlit.runtime.scriptrunner")
        get_script_run_ctx = getattr(scriptrunner, "get_script_run_ctx", None)
        if get_script_run_ctx is None:
            return False
        return get_script_run_ctx() is not None
    except Exception:
        return False

def _run_as_streamlit_target():
    """Entry point when this file is launched with `streamlit run run_app.py`."""
    from app import ResumeApp
    app = ResumeApp()
    app.main()

def main():
    """Main function to set up chromedriver and run the application"""
    print("Starting Smart AI Resume Analyzer...")
    skip_setup = os.environ.get("SKIP_CHROMEDRIVER_SETUP", "").lower() in {"1", "true", "yes"}
    
    # Run the chromedriver setup script silently
    setup_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "setup_chromedriver.py")
    
    if os.path.exists(setup_script) and not skip_setup:
        try:
            # Run the setup script with output redirected to null
            with open(os.devnull, 'w') as devnull:
                setup_env = os.environ.copy()
                setup_env["NON_INTERACTIVE"] = "1"
                setup_timeout = int(os.environ.get("CHROMEDRIVER_SETUP_TIMEOUT", "25"))
                subprocess.run(
                    [sys.executable, setup_script],
                    stdout=devnull,
                    stderr=devnull,
                    stdin=subprocess.DEVNULL,
                    timeout=setup_timeout,
                    check=False,
                    env=setup_env
                )
        except subprocess.TimeoutExpired:
            # Continue app startup even if setup hangs
            print("Chromedriver setup timed out. Continuing startup...")
        except Exception:
            # Silently continue even if setup fails
            pass
    
    # Start the Streamlit application
    print("Starting application...")
    app_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")
    
    if os.path.exists(app_script):
        try:
            # Use subprocess to run streamlit
            subprocess.run([sys.executable, "-m", "streamlit", "run", app_script])
        except Exception as e:
            print(f"Error starting application: {str(e)}")
            sys.exit(1)
    else:
        print(f"Application script not found at {app_script}")
        sys.exit(1)

if __name__ == "__main__":
    if _running_in_streamlit():
        _run_as_streamlit_target()
    else:
        main()

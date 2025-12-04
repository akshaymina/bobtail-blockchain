
# Run Plots A–E with progress logs.
import os, sys, subprocess, time
from bobtail.utils import log

def run_script(script):
    here = os.path.dirname(__file__)
    env = os.environ.copy()
    env['PYTHONPATH'] = here + os.pathsep + env.get('PYTHONPATH','')
    log(f"-- {script} starting …")
    subprocess.check_call([sys.executable, os.path.join(here, script)], env=env)
    log(f"-- {script} done.")

def main():
    log("Starting Bobtail full simulation suite (Plots A–E)…")
    run_script("experiments/plot_A_fig5_cdf.py")
    run_script("experiments/plot_B_variance_ratio.py")
    run_script("experiments/plot_C_double_spend.py")
    run_script("experiments/plot_D_selfish_mining.py")
    run_script("experiments/plot_E_orphan_rate.py")
    log("All plots completed. See outputs/ directory.")

if __name__ == '__main__':
    main()

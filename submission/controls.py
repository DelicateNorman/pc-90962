"""Check that sign tests reject a changed sector and corrupted coefficients."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path
with redirect_stdout(StringIO()):
    ns=run_path(str(Path(__file__).with_name("coeffs.py")))
check,e,o,X=(ns[t] for t in ('check','e','o','X'))
unreflected=2*ns['b']**2*ns['a']*ns['c']
for name,test in [('large_sector_factor',e**2+16*o**2),
                  ('reversed_real',-e),
                  ('zero_high_coefficient',e-e[320]*X**320),
                  ('missing_reflection',unreflected)]:
    try:
        check(name,test)
    except ArithmeticError:
        print('rejected',name)
    else:
        raise RuntimeError(name)

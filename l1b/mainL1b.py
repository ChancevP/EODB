
# MAIN FUNCTION TO CALL THE L1B MODULE

from l1b.src.l1b import l1b

# Directory - this is the common directory for the execution of the E2E, all modules
auxdir = r'C:\\Users\\Chance von Preyss\\Desktop\\Master-Studium Space Engineering M.Sc\\Semester 3 Madrid\\Earth Observation Data Processing\\eodp_students-master\\eodp_students-master\\auxiliary'
indir = r"C:\\Users\\Chance von Preyss\\Desktop\\Master-Studium Space Engineering M.Sc\\Semester 3 Madrid\\Earth Observation Data Processing\\EODP_TER_2021-20250918T151954Z-1-001\\EODP_TER_2021\\EODP-TS-L1B\\input"
outdir = r"C:\\Users\\Chance von Preyss\\Desktop\\Master-Studium Space Engineering M.Sc\\Semester 3 Madrid\\Earth Observation Data Processing\\EODP_TER_2021-20250918T151954Z-1-001\\EODP_TER_2021\\EODP-TS-L1B\\myoutput"

# Initialise the ISM
myL1b = l1b(auxdir, indir, outdir)
myL1b.processModule()

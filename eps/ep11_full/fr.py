import sys; sys.path.insert(0, '/home/claude/ep11')
from cshots import *
ims = [cv2.resize(frame(float(a)), (240, 427)) for a in sys.argv[2:]]
cv2.imwrite(sys.argv[1], cv2.cvtColor(np.hstack(ims), cv2.COLOR_RGB2BGR))

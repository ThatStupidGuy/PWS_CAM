import matplotlib.pyplot as plt
import pyrtools as pyrt
import time

def steerablePyr(img):
    frame = plt.imread(img)
    filter = 'sp3_filters'
    pyr = pyrt.pyramids.SteerablePyramidSpace(img, height = 4, order =3)
    imgList = []
    for b in range(pyr.num_orientations):
        band = pyr.pyr_coeffs[(1,b)]
        imgList.append(band)

    pyrt.imshow(imgList, zoom=2, col_wrap=4);

def getCompSteerablePyramid(img):
    compPyr = pyrt.pyramids.SteerablePyramidFreq(img, order=2, is_complex=True)
    return compPyr

def getMovementVector(img):
    pyr = getCompSteerablePyramid(img)
    pyrt.pyrshow(pyr.pyr_coeffs)
    
    time.sleep(4)

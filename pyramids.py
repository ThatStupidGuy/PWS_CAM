import matplotlib.pyplot as plt
import pyrtools as pyrt
import numpy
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
    compPyr = pyrt.pyramids.SteerablePyramidFreq(img, order=1, is_complex=True)
    return compPyr

def getMovementVector(img):
    pyr = getCompSteerablePyramid(img)
    phases = pyr.pyr_coeffs # Ae^(iphi) = A*cos(phi) + A*i*sin(phi) -> phi = Arg(coef1,coef2)
    fig = pyrt.pyrshow(pyr.pyr_coeffs)
    plt.show()
    time.sleep(10)


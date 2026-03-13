import numpy as np
from matplotlib import cm
import matplotlib.pyplot as plt
import os
from mpl_toolkits.mplot3d import Axes3D
from sympy import *
import imageio
import glob

def generateValues(A, vars):
    a1, a2, a3 = vars

    t = Symbol('t')

    f1 = lambdify((a1,a2,a3,t), A[0], "numpy")
    f2 = lambdify((a1,a2,a3,t), A[1], "numpy")
    f3 = lambdify((a1,a2,a3,t), A[2], "numpy")

    

    return f1, f2, f3


def plotPoints3D(A, vars, time, minx = -5, maxx = 5, miny = -5, maxy = 5, minz = -5,maxz = 5, scaled = True):

    f1, f2, f3 = generateValues(A, vars)

    x = np.linspace(minx, maxx, 20)
    y = np.linspace(miny, maxy, 20)
    z = np.linspace(minz, maxz, 20)

    A1, A2, A3 = np.meshgrid(x,y,z)

    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    ax.set_xlim(minx*4,maxx*4)
    ax.set_ylim(miny*4, maxy*4)
    ax.set_zlim(minz*4, maxz*4)

    X = f1(A1,A2,A3,time)
    Y = f2(A1,A2,A3,time)
    Z = f3(A1,A2,A3,time)

    #ax.plot_surface(X,Y,Z)

    ax.scatter(X,Y,Z, s = 5)

    ax.set_title(f"t = {time}")
    ax.set_xlabel(str(vars[0]))
    ax.set_ylabel(str(vars[1]))
    ax.set_zlabel(str(vars[2])) 
    plt.show()

def plotIsoSurface3D(A, vars, time, iso_dict,
                     minx=-2, maxx=2,
                     miny=-2, maxy=2,
                     minz=-2, maxz=2,
                     resolution=30, ax = None):

    f1, f2, f3 = generateValues(A, vars)

    created_ax = False

    if ax is None:
        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')
        ax.set_xlim(minx*4,maxx*4)
        ax.set_ylim(miny*4,maxy*4)
        ax.set_zlim(minz*4, maxy*4)
        created_ax = True 

    # cuál coordenada se fija
    coord = list(iso_dict.keys())[0]
    values = iso_dict[coord]

    if coord == "a3":

        x = np.linspace(minx, maxx, resolution)
        y = np.linspace(miny, maxy, resolution)
        A1, A2 = np.meshgrid(x, y, indexing='ij')

        for v in values:
            A3 = np.full_like(A1, v)

            X = f1(A1,A2,A3,time)
            Y = f2(A1,A2,A3,time)
            Z = f3(A1,A2,A3,time)

            ax.plot_surface(X,Y,Z,alpha=0.7)

    elif coord == "a2":

        x = np.linspace(minx, maxx, resolution)
        z = np.linspace(minz, maxz, resolution)
        A1, A3 = np.meshgrid(x, z, indexing='ij')

        for v in values:
            A2 = np.full_like(A1, v)

            X = f1(A1,A2,A3,time)
            Y = f2(A1,A2,A3,time)
            Z = f3(A1,A2,A3,time)

            ax.plot_surface(X,Y,Z,alpha=0.7)

    elif coord == "a1":

        y = np.linspace(miny, maxy, resolution)
        z = np.linspace(minz, maxz, resolution)
        A2, A3 = np.meshgrid(y, z, indexing='ij')

        for v in values:
            A1 = np.full_like(A2, v)

            X = f1(A1,A2,A3,time)
            Y = f2(A1,A2,A3,time)
            Z = f3(A1,A2,A3,time)

            ax.plot_surface(X,Y,Z,alpha=0.7)

    ax.set_title(f"Isosurfaces {coord} = const, t = {time}")

    ax.set_xlabel(str(vars[0]))
    ax.set_ylabel(str(vars[1]))
    ax.set_zlabel(str(vars[2]))

    if created_ax:
        plt.show()

    return ax 

def plotExtSurfaces3D(A, vars, time, min2x=-2, max2x=2, min2y=-2, max2y=2, min2z=-2, max2z=2, ax = None):

    created_ax = False

    if ax is None:
        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')
        ax.set_xlim(min2x*4,max2x*4)
        ax.set_ylim(min2y*4,max2y*4)
        ax.set_zlim(min2z*4, max2y*4)
        created_ax = True


    surfaces =  {"a1": [min2x, max2x] , "a2": [min2y, max2y] , "a3": [min2z, max2z]}


    
    for coord, values in surfaces.items():
        plotIsoSurface3D(A, vars, time, {coord: values}, minx= min2x, maxx=max2x, 
                         miny=min2y, maxy=max2y, 
                         minz=min2z, maxz=max2z, ax = ax)
    
    ax.set_title(f"Material Boundary, t={time}")

    ax.set_xlabel(str(vars[0]))
    ax.set_ylabel(str(vars[1]))
    ax.set_zlabel(str(vars[2]))

    if created_ax:
        plt.show()

    return ax 

def plotSequence3D(A, vars, finalTime, steps, dirName):

    os.makedirs(dirName, exist_ok=True)

    times = np.linspace(0,finalTime,steps)

    for t in times:
        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')

        ax.set_xlim(-10, 10)
        ax.set_ylim(-10,10)
        ax.set_zlim(-10,10)

        plotExtSurfaces3D(A, vars, t, ax = ax)

        filename = os.path.join(dirName, f"deformation_t_{t:.2f}.png")

        plt.savefig(filename, dpi=300)
        plt.close(fig)
      
def makeGif(dirName):
    # searches for all generated images

    route = glob.glob(os.path.join(dirName, "deformation_t_*.png"))
    files = sorted(route, key=lambda x: float(x.split("_")[-1].replace(".png","")))

    images = []

    for filename in files:
        images.append(imageio.imread(filename))

    gif_path = os.path.join(dirName, "deformation.gif")
    imageio.mimsave(gif_path, images, duration=0.7)

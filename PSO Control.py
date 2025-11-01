import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, Arrow
from matplotlib.widgets import Slider
from matplotlib.animation import FuncAnimation

def main():
    
    link_lengths = [5,5,5,5]
    joint_angles = [45,-45,45,90]

    Manipulator(4,link_lengths, joint_angles)
    
    '''
    fig, ax = plt.subplots()
    ax.axis([-10,10,0,10])
    ax.plot([0,5],[0,6])
    ax.plot([5,10],[6,6])
    ax.plot([10,-5],[6,8])
    plt.show()
    '''


  

#Number of links, Link Lengths
def Manipulator(num_links = 3,link_lengths = None,joint_angles = None):
    #If you don't pass link lengths or joint angles
    if link_lengths is None:
        link_lengths = np.ones(num_links)
    if joint_angles is None:
        joint_angles = np.zeros(num_links)

    
    
    
    fig, ax = plt.subplots()
    link = np.zeros(num_links)
    prev_cord = [0,0]
    current_cord = [0,0]

    #Drawing Reference Ground
    ax.plot([-1,1],[0,0],'k')
    ax.plot([-1.5,-1],[-0.5,0],'k')
    ax.plot([-1,-0.5],[-0.5,0],'k')
    ax.plot([-0.5,0],[-0.5,0],'k')
    ax.plot([0,0.5],[-0.5,0],'k')
    ax.plot([0.5,1],[-0.5,0],'k')
    
    for links in range(num_links):
        
        #Calculating end of a given links using link lenghts and joint angles
        # user gives as input
        x = round(link_lengths[links]*np.cos(np.radians(joint_angles[links])),2)
        y = round(link_lengths[links]*np.sin(np.radians(joint_angles[links])),2)
        current_cord.append([x,y])

        angle = np.rad2deg(np.atan2(y,x))
        print(f"link {links} info: x - {x}, y - {y}, angle - {angle}")
        #If there is no change in the x or y coord, then it remains the previous coord
        if y == 0:
            y = prev_cord[1]
        else:
            y = y + prev_cord[1]
            
        if x == 0:
            x = prev_cord[0]
        else:
            x = x + prev_cord[0]
       
        ax.plot([prev_cord[0],x], [prev_cord[1],y],color="#A212A2")

        
        
        
        prev_cord[0] = x
        prev_cord[1] = y
        
    
    max_reach = sum(link_lengths)
    ax.axis([-max_reach, max_reach,-max_reach, max_reach])
    plt.show()
    
def fkine(numJoints):
    DH = []
    A_mats = np.zeros(4,4,numJoints)

    #for joint in range(numJoints):
        
    
#The goal of this script is to implement a Particle Swarm Optimization (PSO) algorithm
#def pso():

    #Do the thing


# There is a variable called __name__ that is automatically set by python based on 
#if the script was run directly or imported as a module.
if __name__ == "__main__": 
    main()
    
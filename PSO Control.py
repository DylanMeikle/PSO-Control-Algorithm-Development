import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, Arrow
from matplotlib.widgets import Slider
from matplotlib.animation import FuncAnimation

def main():
    
    link_lengths = [5,5,5,5]
    joint_angles = [-45,-90,-135,-180]

    Manipulator(4,link_lengths, joint_angles)

    pso(8,20)
    
#Number of links, Link Lengths, Joint Angles
def Manipulator(num_links = 3,link_lengths = None,joint_angles = None):
    #If you don't pass link lengths or joint angles set all lengths to 1 and angles to 0
    if link_lengths is None:
        link_lengths = np.ones(num_links)
    if joint_angles is None:
        joint_angles = np.zeros(num_links)

    
    
    #Initializing plot and coords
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

        #Debugging
        #angle = np.rad2deg(np.atan2(y,x))
        #print(f"link {links} info: x - {x}, y - {y}, angle - {angle}")

        #If there is no change in the x or y coord, then it remains the previous coord
        # Otherwise, the calculated value of x or y plus the previous coordiate 
        if y == 0:
            y = prev_cord[1]
        else:
            y = y + prev_cord[1]
            
        if x == 0:
            x = prev_cord[0]
        else:
            x = x + prev_cord[0]

        #plotting the next link with it's first coords at the end coords of the previous link
        ax.plot([prev_cord[0],x], [prev_cord[1],y],color="#A212A2")

        #Savings previous coordinate for reference in next iteration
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
def pso(swarm = 8, iterations = 20):

    '''
    https://ietresearch.onlinelibrary.wiley.com/doi/full/10.1049/ell2.70038
    https://www.mathworks.com/help/gads/particle-swarm-optimization-algorithm.html
    
    
    '''

    gbest       #Global best particle soln
    pbest       #Personal best particle soln
    wm = 5      #Constant weight for momentum
    wb = 5      #Constant weight for particle best
    wg = 5      #Constant weight for global best velocities of the swarm
    Vlb         #Vector from particle's position (x(p,k)) to the same particle's personal best fitness location
    Vgb         #Vector from particle's position to swarm's global best fitness location
    max_range = 10

    # array of # in swarm x 2 (for x and y) filled with random #'s
    x = np.zeros(swarm,2,iterations)
    x[:,:,0] = np.random.randint(-max_range,max_range,size=(swarm, 2))
    # array of zeros for velocities (to be populated).
    v = np.zeros(swarm, 2,iterations)

    x()

    for iteration in range(iterations):
        for particles in range(swarm):
                
                Vlb  
                Vgb  
                #velocity of particle p at time step k
                v[p,:,k+1] = wm * v[p,k] + wb * Vlb + wg * Vgb
                #Update the position
                x[p,:,k+1] = x[p,k] + v[p,k+1] * iteration


    #fig, ax = plt.subplots()


# There is a variable called __name__ that is automatically set by python based on 
#if the script was run directly or imported as a module.
if __name__ == "__main__": 
    main()
    
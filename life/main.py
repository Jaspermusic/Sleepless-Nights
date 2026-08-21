import random, os, time

from simple_colors import *

def print_board():

    os.system('clear')
    width = int(area.split('x')[0])
    height = int(area.split('x')[1])

    for i in range(height):
        for j in range(width):
            if [j,i] in people1:
                print('|' + yellow('x'), end="")
            elif [j,i] in people2:
                print('|' + cyan('x'), end="")
            elif [j,i] in food:
                print('|' + red('o'), end="")
            elif [j,i] in people1_kill_spot:
                print('|' + yellow('-') , end="")
            elif [j,i] in people2_kill_spot:
                print('|' + cyan('-') , end="")
            else:
                print('| ', end="")
        print('|')
    # print('_'*width*2)


def add_new_area():

    global area, area_map
    width = int(area.split('x')[0])
    height = int(area.split('x')[1])
    width += 1
    height += 1

    area = str(width) + 'x' + str(height)
    area_map = []
    for i in range(int(area.split('x')[0])):
        for j in range(int(area.split('x')[1])):
            area_map.append([i, j])


def get_new_place():

    width = int(area.split('x')[0])
    height = int(area.split('x')[1])

    tmp_area_map = area_map

    for i in range(height*width): # number of attempts
        loc = random.choice(tmp_area_map)
        if (loc in people1) or (loc in people2) or (loc in food):
            tmp_area_map.remove(loc)
            continue
        else:
            return loc


def move_step(people):

    global food
    width = int(area.split('x')[0])
    height = int(area.split('x')[1])

    for i in range(len(people)):

        loc = people[i].copy()
        direction_list = [0, 1, 2, 3, 4, 5, 6, 7] # 0 up, 1 right, 2 down, 3 left, 4 up right, 5 down right, 6 down left, 7 up left

        for _ in range(8): # 8 possible directions
            direction = random.choice(direction_list)
            if direction == 0:
                loc[1] -= 1
            elif direction == 1:
                loc[0] += 1
            elif direction == 2:
                loc[1] += 1
            elif direction == 3:
                loc[0] -= 1
            elif direction == 4:
                loc[1] -= 1
                loc[0] += 1
            elif direction == 5:
                loc[1] += 1
                loc[0] += 1
            elif direction == 6:
                loc[1] += 1
                loc[0] -= 1
            elif direction == 7:
                loc[1] -= 1
                loc[0] -= 1

            if (loc in people) or (loc not in area_map):
                direction_list.remove(direction)
                continue
            else:
                if (loc in food):
                    # if len(people) % 2  == 0:
                        # add_new_area()
                    food.append(get_new_place())
                    people.append(get_new_place())
                    food.remove(loc)
                people[i] = loc
                break
    return people


def check_kill():
    global people1, people2

    for people1_loc in people1:
        for people2_loc in people2:
            if people1_loc == people2_loc:
                x = people1_loc[0]
                y = people2_loc[1]
                neighbour_cells = [[x-1, y-1], [x-1, y+1], [x+1, y-1], [x+1, y+1], [x-1, y], [x+1, y], [x, y-1], [x, y+1]]
                people1_neighbour = 0
                people2_neighbour = 0
                for xx in people1:
                    if xx in neighbour_cells: people1_neighbour += 1
                for yy in people2:
                    if yy in neighbour_cells: people2_neighbour += 1
                if people1_neighbour > people2_neighbour:
                    people2.remove(people1_loc)
                    people2_kill_spot.append(people1_loc)
                elif people1_neighbour < people2_neighbour:
                    people1.remove(people1_loc)
                    people1_kill_spot.append(people1_loc)


def main():
    global people1, people2

    frame_rate = 10
    speed = 0.1
    for i in range(frame_rate):
        print_board()
        time.sleep(speed/frame_rate)
    people1 = move_step(people1)
    people2 = move_step(people2)

    if len(people1) > 10 or len(people2) > 10:
        check_kill()
    main()


global people1, people2, food, area, area_map, people1_kill_spot, people2_kill_spot

people1 = [[0,0]]
people2 = [[1,1]]
food = [[0,2], [0,4], [0,6]]

area = '10x10'

people1_kill_spot = []
people2_kill_spot = []
area_map = []
for i in range(int(area.split('x')[0])):
    for j in range(int(area.split('x')[1])):
        area_map.append([i, j])

try:
    main()
except:
    print()

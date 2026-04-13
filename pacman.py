import pygame   # بنادي علي المكتبه الاعاب 
import sys      # كتبه النظام علشان اقدر اقفل اللبعه   
import math
import random
from collections import deque

directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

def bfs(maze, start, target):
    queue = deque([(start, [start])])
    visited = set()
    while queue:
        current_pos, path = queue.popleft()
        if current_pos == target:
            return path
        if current_pos in visited:
            continue
        visited.add(current_pos)
        r, c = current_pos
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) and maze[nr][nc] == 0:
                queue.append(((nr, nc), path + [(nr, nc)]))
    return None

class Maze :
    def __init__(self):
        self.data= [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]
        self.tile_size= 40  #حجم المربع 40 بيكسل 
        self.wall_color=(0, 0, 150)    # أزرق غامق
        self.point_color = (255, 255, 0) # أصفر
        self.pellets = []

        for r in range(len(self.data)):
            for c in range(len(self.data[r])):
                if self.data[r][c] == 0:
                    self.pellets.append([c * self.tile_size + self.tile_size // 2, 
                                         r * self.tile_size + self.tile_size // 2])


    def draw(self,screen):
        for row_index , row in enumerate(self.data):
            for col_index, cell in enumerate(row):
                x = col_index * self.tile_size
                y = row_index * self.tile_size

                if cell==1:
                    pygame.draw.rect(screen, self.wall_color,(x,y,self.tile_size,self.tile_size))
                

                elif cell==0:
                    center_x=x+ self.tile_size // 2
                    center_y=y+ self.tile_size // 2
                    pygame.draw.circle(screen,self.point_color,(center_x ,center_y),4)



my_maze = Maze()
pygame.init()   #لتهيئة المكتبه 
WIDTH , HEIGHT = 800,600


screen = pygame.display.set_mode((WIDTH , HEIGHT)) #1. pygame.display#وظيفتها: أي حاجة ليها علاقة بفتح نافذة، تغيير حجمها#وضع عنوان لها، أو حتى تحديث الصور عليها#لازم تبدأ بكلمة display#2. set_mode((width, height))#هي اللي بتقول للكمبيوترافتحنافذة جديدة بالمقاسات دي #الـ mode هنا يقصد بيه دقة الشاشة (Resolution).#ازم نحط الأرقام جوه قوسين زيادة (( ))# لأنها بتاخد المقاسات كـ (Tuple).




pygame.display.set_caption("Pac-Man AI Project") #3. set_caption("Name")#  لوضع عنوان للعبه 

clock = pygame.time.Clock()

player_x, player_y = 60, 60 
speed = 4
score = 0
lives = 3
ghosts = [[740, 540], [740, 60]]

# متغيرات الأنيميشن للفم
mouth_angle = 0
mouth_speed = 3
angle_offset = 0

def can_move(x, y, maze_data, tile_size):
    # تحويل الإحداثيات لمكان في المصفوفة
    col = int(x // tile_size)
    row = int(y // tile_size)
    if 0 <= row < len(maze_data) and 0 <= col < len(maze_data[0]):
        return maze_data[row][col] == 0
    return False

def game_over_screen():
    screen.fill((0, 0, 0))
    font = pygame.font.SysFont(None, 40)
    text = font.render("GAME OVER", True, (255, 0, 0))
    screen.blit(text, (WIDTH//2 - 120, HEIGHT//2 - 30))
    pygame.display.flip()
    pygame.time.delay(2000)


my_maze = Maze()

running = True 
while running :
    screen.fill((0, 0, 0))

    for event in pygame.event.get():

      #4. pygame.event.get()
      #  بتعمل إيه؟ دي أهم "جاسوس" في اللعبة. 
      #  الكمبيوتر طول ما اللعبة شغالة بيسجل 
      #  (أي حركة ماوس، أي ضغطة زرار، أي محاولة قفل للنافذة
      # event.get بتروح تجيب كل التسجيلات دي في قائمة
      # عشان نقدر نشوف المستخدم عمل إيه ونرد عليه.


        if event.type == pygame.QUIT:


            #5. if event.type == pygame.QUIT:
            # تعني  لو كان نوع الحدث هو خروج QUIT


           running = False  

    keys = pygame.key.get_pressed()
    new_x, new_y = player_x, player_y
    if keys[pygame.K_RIGHT]: 
        new_x += speed
        angle_offset = 0
    elif keys[pygame.K_LEFT]: 
        new_x -= speed
        angle_offset = 180
    elif keys[pygame.K_UP]: 
        new_y -= speed
        angle_offset = 90
    elif keys[pygame.K_DOWN]: 
        new_y += speed
        angle_offset = 270


    if can_move(new_x, new_y, my_maze.data, my_maze.tile_size):
        player_x, player_y = new_x, new_y

    

    for g in ghosts:
        new_gx, new_gy = g[0], g[1]
        if player_x > g[0]: new_gx += 1
        elif player_x < g[0]: new_gx -= 1
        if player_y > g[1]: new_gy += 2 # الشبح الثاني أسرع قليلاً
        elif player_y < g[1]: new_gy -= 2

        # منع الشبح من اختراق الحائط
        if can_move(new_gx, new_gy, my_maze.data, my_maze.tile_size):
            g[0], g[1] = new_gx, new_gy
        elif can_move(new_gx, g[1], my_maze.data, my_maze.tile_size):
            g[0] = new_gx
        elif can_move(g[0], new_gy, my_maze.data, my_maze.tile_size):
            g[1] = new_gy



    if math.hypot(player_x - g[0], player_y - g[1]) < 20:
            lives -= 1
            player_x, player_y = 60, 60 # إعادة البداية
            if lives <= 0:
                game_over_screen()
                running = False


    for p in my_maze.pellets[:]:
        if math.hypot(player_x - p[0], player_y - p[1]) < 15:
            my_maze.pellets.remove(p)

    my_maze.draw(screen)

    # انيميشن فم باكمان
    mouth_angle += mouth_speed
    if mouth_angle > 30 or mouth_angle < 0:
        mouth_speed *= -1
    
    start_angle = math.radians(angle_offset + mouth_angle)
    end_angle = math.radians(angle_offset + 360 - mouth_angle)

    # رسم باكمان بالفم المتحرك
    pygame.draw.arc(screen, (255, 255, 0), (int(player_x) - 15, int(player_y) - 15, 30, 30), start_angle, end_angle, 15)
    
    for g in ghosts:
        pygame.draw.circle(screen, (255, 0, 0), (int(g[0]), int(g[1])), 15) # رسم الأشباح

    pygame.display.flip() 

    #6. pygame.display.flip()
    #معناها: "قلب الشاشة". يعني بعد ما اتلون اظهر اللون 


    clock.tick(60)


pygame.quit() #بيقفل مكتبة pygame
sys.exit()    #بيقفل برنامج بايثون نفسه عشان ميفضلش شغال في الخلفية ويسحب من الرامات.

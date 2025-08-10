import pygame
import random  #随机选择
WIDTH = 600
HEIGHT = 600


class Snake:
    def __init__(self, screen):
        self.screen = screen
        self.body = []
        self.fx = pygame.K_RIGHT
        self.init_body()

    def init_body(self, length=5):
       # left , top = (0 , 0)
        for i in range(5):
            if self.body:
                left, top = self.body[0].left,self.body[0].top
                node=pygame.Rect(left+20,top,20,20)
            else:
                node = pygame.Rect(0, 0, 20, 20)
            self.body.insert(0, node)
    def draw_snake(self):
        for n in self.body:
            pygame.draw.rect(self.screen,(62,122,178),n,0)
    def add_node(self):
        if self.body:
            left,top = self.body[0].left,self.body[0].top
            if self.fx == pygame.K_RIGHT:
                left += 20
            elif self.fx == pygame.K_LEFT:
                left -= 20
            elif self.fx == pygame.K_UP:
                top -= 20
            else:
                top += 20
            node = pygame.Rect(left,top,20,20)
            self.body.insert(0, node)

    def del_node(self):
        self.body.pop()#删最后一个节点
    def move(self):
        self.del_node()
        self.add_node()
    def change(self,fx):
        LR = [pygame.K_LEFT,pygame.K_RIGHT]
        UD = [pygame.K_UP,pygame.K_DOWN]
        if fx in LR+UD:
            if fx in LR and self .fx in LR:
                return
            if fx in UD and self .fx in UD:
                return
            self.fx = fx

    def is_dead(self):
        if self.body[0].left not in range(WIDTH):
            return True
        if self.body[0].top not in range(HEIGHT):
            return True
        if self.body[0]  in self.body[1:]:
            return True




class Food:
    def __init__(self):
        self.node = pygame.Rect(200,200,20,20)
        self.flag = False
    def set(self):
        all_x_point = range(20,WIDTH-20,20)
        all_y_point = range(20,HEIGHT-20,20)
        left = random.choice(all_x_point)
        top = random.choice(all_y_point)
        self.node = pygame.Rect(left,top,20,20)
        self.flag = False
    def reset(self):
        self.flag = True


def main():
    pygame.init()  #初始化窗口
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock =pygame.time.Clock()
    sk = Snake(screen)
    fd = Food()


    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
            if e.type == pygame.KEYDOWN:
                sk.change(e.key)
                if e.key == pygame.K_SPACE:
                    sk = Snake(screen)
                    fd = Food()



        screen.fill((255, 255, 255))


        sk.draw_snake()
        sk.move()


        if sk.is_dead():
           pygame.quit()


        if fd.flag:
           fd.set()
        pygame.draw.rect(screen,(231,175,95),fd.node,0)

        if sk.body[0] == fd.node:
            sk.add_node()
            fd.reset()

        clock.tick(15)

        pygame.display.update()
if __name__ == '__main__':
    main()

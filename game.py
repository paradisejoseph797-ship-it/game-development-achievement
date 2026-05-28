import pygame
import random

pygame.init()

class Player:
   def __init__(self, x, y, color):
       self.x = x
       self.y = y
       self.size = 40
       self.speed = 5
       self.color = color #(0, 120, 255)

   def move(self):
       keys = pygame.key.get_pressed()
       if keys[pygame.K_LEFT]:
           self.x -= self.speed
       if keys[pygame.K_RIGHT]:
           self.x += self.speed
       if keys[pygame.K_UP]:
           self.y -= self.speed
       if keys[pygame.K_DOWN]:
           self.y += self.speed

   def draw(self, screen):
       pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))

class Coin:
   def __init__(self):
       self.size = 20
       self.color = (255, 215, 0)
       self.x = random.randint(50, 450)
       self.y = random.randint(50, 350)

   def move_random(self):
       self.x = random.randint(50, 450)
       self.y = random.randint(50, 350)
   def draw(self, screen):
       pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))

class Game:
   def __init__(self):
       self.screen = pygame.display.set_mode((500, 400))
       self.clock = pygame.time.Clock()
       self.font = pygame.font.SysFont(None, 30)
       self.running = True
       self.player = Player(100, 100,"green")
       self.coin = Coin()
       self.score = 0

   def check_collision(self):
       player_rect = pygame.Rect(self.player.x, self.player.y, self.player.size, self.player.size)
       coin_rect = pygame.Rect(self.coin.x, self.coin.y, self.coin.size, self.coin.size)

       if player_rect.colliderect(coin_rect):
           self.score += 1
           self.coin.move_random()

   def draw_score(self):
       text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
       self.screen.blit(text, (10, 10))

   def run(self):
       while self.running:
           for event in pygame.event.get():
               if event.type == pygame.QUIT:
                   self.running = False

           self.player.move()
           self.check_collision()

           self.screen.fill((30, 30, 30))
           self.player.draw(self.screen)
           self.coin.draw(self.screen)
           self.draw_score()

           if self.score == 15:
               win_text = self.font.render("You Win!", True, (0, 255, 0))
               self.screen.fill((0, 0, 0))
               self.screen.blit(win_text, (200, 180))

           pygame.display.flip()
           self.clock.tick(60)

       pygame.quit()

game = Game()
game.run()




import pygame
import random

def main():
    pygame.init()

    monitor = pygame.display.Info()

    height = int(monitor.current_h * 0.85)
    width = int(height * 0.6)
    screen = pygame.display.set_mode((width, height))

    pygame.display.set_caption("Cosmo")

    background_color = (25, 25, 45)

    clock = pygame.time.Clock()
    fps = 60

    player = create_player(width, height)

    health = 3
    game_over = False

    font = pygame.font.Font(None, 36)
    game_over_font = pygame.font.Font(None, 72)

    projectiles = []
    obstacles = []
    collectibles = []
    score = 0

    obstacle_timer = pygame.USEREVENT + 1
    pygame.time.set_timer(obstacle_timer, 1000)

    collectible_timer = pygame.USEREVENT + 2
    pygame.time.set_timer(collectible_timer,2000)

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and game_over == False:
                    shoot_projectile(player, projectiles)

                elif event.key == pygame.K_r and game_over:
                    health = 3
                    score = 0
                    game_over = False

                    projectiles.clear()
                    obstacles.clear()
                    collectibles.clear()

                    player = create_player(width, height)

            elif event.type == obstacle_timer and game_over == False:
                spawn_obstacle(obstacles, width)

            elif event.type == collectible_timer and  game_over == False:
                spawn_collectible(collectibles, width)

        if not game_over:
            move_player(player, width)
            move_projectiles(projectiles)
            move_obstacles(obstacles, height)
            move_collectibles(collectibles, height)
            check_collisions(projectiles, obstacles)
            health = check_player_collision(player, obstacles, health)
            score = check_collectible_collision(player, collectibles, score)

            if health <= 0:
                game_over = True

        screen.fill(background_color)
        pygame.draw.rect(screen, (180, 150, 230), player)

        for projectile in projectiles:
            pygame.draw.rect(screen, (255, 255, 150), projectile)

        for obstacle in obstacles:
            pygame.draw.rect(screen,(220, 100, 100), obstacle)

        for collectible in collectibles:
            pygame.draw.rect(screen, (100, 220, 150), collectible)

        health_text = font.render(f"Health: {health}", True, (255, 255, 255))
        screen.blit(health_text, (10,10))

        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        score_x = width - score_text.get_width() - 10
        screen.blit(score_text,(score_x, 10))

        if game_over:
            game_over_text = game_over_font.render("GAME OVER", True, (255, 255, 255))
            game_over_rect = game_over_text.get_rect(center=(width // 2, height // 2))
            screen.blit(game_over_text, game_over_rect)
            final_score_text = font.render(f"FINAL SCORE: {score}", True, (255, 255, 255))
            final_score_rect = final_score_text.get_rect(center=(width // 2, height // 2+ 50))
            screen.blit(final_score_text, final_score_rect)

            restart_text = font.render("Press R to Restart", True, (255, 255, 255))
            restart_rect = restart_text.get_rect(center=(width // 2, height // 2 + 90))
            screen.blit(restart_text, restart_rect)

        pygame.display.flip()
        clock.tick(fps)

    pygame.quit()

def create_player(width, height):
    player_width = 80
    player_height = 80

    player_x = (width - player_width) // 2
    player_y = height - player_height -20

    player = pygame.Rect(player_x, player_y, player_width, player_height)

    return player

def move_player(player, width):
    speed = 5
    keys = pygame.key. get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= speed

    if keys [pygame.K_RIGHT]:
        player.x += speed

    if player.left <  0:
        player.left = 0

    if player.right > width:
        player.right = width

def shoot_projectile(player, projectiles):
    projectile_width = 10
    projectile_height = 20

    projectile_x = player.centerx - projectile_width // 2
    projectile_y = player.top - projectile_height

    projectile = pygame.Rect(projectile_x, projectile_y, projectile_width, projectile_height)

    projectiles.append(projectile)
    
def move_projectiles(projectiles):
    speed = 8

    for projectile in projectiles.copy():
        projectile.y -= speed

        if projectile.bottom < 0:
            projectiles.remove(projectile)

def spawn_obstacle(obstacles, width):
    obstacle_width = 60
    obstacle_height = 60

    obstacle_x = random.randint(0, width - obstacle_width)
    obstacle_y = -obstacle_height

    obstacle = pygame.Rect(obstacle_x, obstacle_y, obstacle_width, obstacle_height)

    obstacles.append(obstacle)

def move_obstacles(obstacles, height):
    speed = 4

    for obstacle in obstacles.copy():
        obstacle.y += speed

        if obstacle.top > height:
            obstacles.remove(obstacle)

def check_collisions(projectiles, obstacles):
    for projectile in projectiles.copy():
        hit = projectile.collidelist(obstacles)

        if hit != -1:
            projectiles.remove(projectile)
            obstacles.pop(hit)

def check_player_collision(player, obstacles, health):
    hit = player.collidelist(obstacles)

    if hit != -1:
        health -= 1
        obstacles.pop(hit)

    return health

def spawn_collectible(collectibles, width):
    collectible_width = 30
    collectible_height = 30

    collectible_x = random.randint(0, width - collectible_width)
    collectible_y = -collectible_height

    collectible = pygame.Rect(collectible_x, collectible_y, collectible_width, collectible_height)
    collectibles.append(collectible)

def move_collectibles(collectibles, height):
    speed = 3

    for collectible in collectibles.copy():
        collectible.y += speed

        if collectible.top > height:
            collectibles.remove(collectible)

def check_collectible_collision(player, collectibles, score):
    hit = player.collidelist(collectibles)

    if hit != -1:
        score += 1
        collectibles.pop(hit)

    return score

if __name__ == "__main__":
    main()
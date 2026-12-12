import pygame
from sys import exit
from random import randint, choice

pygame.init()
screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption("Runner")
clock = pygame.time.Clock()
test_font = pygame.font.Font("font/Pixeltype.ttf", 50)
game_active = True
start_time = 0
score = 0

bg_music = pygame.mixer.Sound("audio/music.wav")
bg_music.set_volume(0.3)
bg_music.play(loops=-1)

sky_surface = pygame.image.load("graphics/Sky.png").convert()
ground_surface = pygame.image.load("graphics/ground.png").convert()

snail_frames = [
    pygame.image.load("graphics/snail/snail1.png").convert_alpha(),
    pygame.image.load("graphics/snail/snail2.png").convert_alpha(),
]
fly_frames = [
    pygame.image.load("graphics/Fly/Fly1.png").convert_alpha(),
    pygame.image.load("graphics/Fly/Fly2.png").convert_alpha(),
]
snail_frame_index = 0
fly_frame_index = 0
snail_surface = snail_frames[snail_frame_index]
fly_surface = fly_frames[fly_frame_index]
obstacle_rect_list = []

player_walk = [
    pygame.image.load("graphics/Player/player_walk_1.png").convert_alpha(),
    pygame.image.load("graphics/Player/player_walk_2.png").convert_alpha(),
]
player_jump = pygame.image.load("graphics/Player/jump.png").convert_alpha()
player_index = 0
player_surface = player_walk[player_index]
player_rect = player_surface.get_rect(midbottom=(80, 300))
player_gravity = 0

gameover_text = test_font.render("Game Over - Tekan Spasi", False, "White")
gameover_rect = gameover_text.get_rect(center=(400, 200))

obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer, 1500)

snail_animation_timer = pygame.USEREVENT + 2
pygame.time.set_timer(snail_animation_timer, 500)

fly_animation_timer = pygame.USEREVENT + 3
pygame.time.set_timer(fly_animation_timer, 200)


def display_score():
    current_time = (pygame.time.get_ticks() - start_time) // 1000
    score_surface = test_font.render(f"Score: {current_time}", False, (64, 64, 64))
    score_rect = score_surface.get_rect(center=(400, 50))
    screen.blit(score_surface, score_rect)
    return current_time


def obstacle_movement(obstacle_list):
    if obstacle_list:
        for obstacle_rect in obstacle_list:
            obstacle_rect.x -= 5
            if obstacle_rect.bottom == 300:
                screen.blit(snail_surface, obstacle_rect)
            else:
                screen.blit(fly_surface, obstacle_rect)
        return [o for o in obstacle_list if o.x > -100]
    return []


def collisions(player, obstacles):
    if obstacles:
        for obstacle_rect in obstacles:
            if player.colliderect(obstacle_rect):
                return False
    return True


def player_animation():
    global player_surface, player_index
    if player_rect.bottom < 300:
        player_surface = player_jump
    else:
        player_index += 0.1
        if player_index >= len(player_walk):
            player_index = 0
        player_surface = player_walk[int(player_index)]
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if game_active:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and player_rect.bottom >= 300:
                    player_gravity = -20
            if event.type == obstacle_timer:
                if choice([True, False, False]):
                    obstacle_rect_list.append(
                        fly_surface.get_rect(midbottom=(randint(900, 1100), 210)))
                else:
                    obstacle_rect_list.append(
                        snail_surface.get_rect(bottomright=(randint(900, 1100), 300)))
            if event.type == snail_animation_timer:
                snail_frame_index = 1 - snail_frame_index
                snail_surface = snail_frames[snail_frame_index]
            if event.type == fly_animation_timer:
                fly_frame_index = 1 - fly_frame_index
                fly_surface = fly_frames[fly_frame_index]
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True
                obstacle_rect_list.clear()
                player_rect.bottom = 300
                player_gravity = 0
                start_time = pygame.time.get_ticks()

    if game_active:
        screen.blit(sky_surface, (0, 0))
        screen.blit(ground_surface, (0, 300))
        score = display_score()

        obstacle_rect_list = obstacle_movement(obstacle_rect_list)

        player_gravity += 1
        player_rect.y += player_gravity
        if player_rect.bottom >= 300:
            player_rect.bottom = 300
        player_animation()
        screen.blit(player_surface, player_rect)

        game_active = collisions(player_rect, obstacle_rect_list)
    else:
        screen.fill((94, 129, 162))
        score_message = test_font.render(f"Skor kamu: {score}", False, "White")
        score_message_rect = score_message.get_rect(center=(400, 280))
        screen.blit(gameover_text, gameover_rect)
        screen.blit(score_message, score_message_rect)

    pygame.display.update()
    clock.tick(60)
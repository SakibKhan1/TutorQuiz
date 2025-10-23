import pygame
import random
import sys

pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("Global Geography Challenge")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 223, 0)
GREEN = (50, 205, 50)
RED = (220, 20, 60)
BLUE = (70, 130, 180)

TITLE_FONT = pygame.font.SysFont("comicsansms", 80)
SUB_FONT = pygame.font.SysFont("arial", 40)
WORD_FONT = pygame.font.SysFont("arial", 70, bold=True)
OPTION_FONT = pygame.font.SysFont("arial", 40)
SENTENCE_FONT = pygame.font.SysFont("arial", 35)
PROGRESS_FONT = pygame.font.SysFont("arial", 35)

check_img = pygame.image.load("correctPic.png")
check_img = pygame.transform.scale(check_img, (250, 250))
#6th grade questions
questions_master = [
    {"word": "", "sentence": "What is speed a measure of?",
     "options": ["How far an object moves", "How fast an object moves", "The direction an object moves", "The mass of an object"],
     "answer": "How fast an object moves"},
    {"word": "", "sentence": "What is velocity?",
     "options": ["Speed with direction", "Speed without direction", "Distance divided by time", "Time divided by distance"],
     "answer": "Speed with direction"},
    {"word": "", "sentence": "A car travels 100 meters in 20 seconds. What is its speed?",
     "options": ["2 m/s", "4 m/s", "5 m/s", "10 m/s"],
     "answer": "5 m/s"},
    {"word": "", "sentence": "If two cars have the same speed but move in opposite directions, do they have the same velocity?",
     "options": ["Yes", "No"],
     "answer": "No"},
    {"word": "", "sentence": "On a distance-time graph, a steeper line means the object is moving...",
     "options": ["Slower", "Faster", "Not moving", "In reverse"],
     "answer": "Faster"},
    {"word": "", "sentence": "If an object changes direction but keeps the same speed, what is happening?",
     "options": ["No motion", "Acceleration", "Constant velocity", "Balanced forces"],
     "answer": "Acceleration"},
    {"word": "", "sentence": "Newton’s First Law is also known as the Law of ______.",
     "options": ["Energy", "Inertia", "Friction", "Gravity"],
     "answer": "Inertia"},
    {"word": "", "sentence": "According to Newton’s First Law, an object in motion stays in motion unless acted on by a ______.",
     "options": ["Balanced force", "Unbalanced force", "Weak force", "Magnetic force"],
     "answer": "Unbalanced force"},
    {"word": "", "sentence": "What is inertia?",
     "options": ["The tendency to resist a change in motion", "The speed of an object", "The force of gravity", "The direction of movement"],
     "answer": "The tendency to resist a change in motion"},
    {"word": "", "sentence": "If a soccer ball rolls across the grass and slows down, what force is acting on it?",
     "options": ["Gravity", "Friction", "Inertia", "Magnetism"],
     "answer": "Friction"},
    {"word": "", "sentence": "Balanced forces cause:",
     "options": ["A change in motion", "Acceleration", "No change in motion", "More gravity"],
     "answer": "No change in motion"},
    {"word": "", "sentence": "Unbalanced forces cause:",
     "options": ["No movement", "A change in speed or direction", "A decrease in mass", "More friction"],
     "answer": "A change in speed or direction"},
    {"word": "", "sentence": "When you push a box and it doesn’t move, what can you say about the forces?",
     "options": ["They are balanced", "They are unbalanced", "The box has no mass", "Gravity is not acting"],
     "answer": "They are balanced"},
    {"word": "", "sentence": "What unit is force measured in?",
     "options": ["Joules", "Newtons", "Watts", "Meters"],
     "answer": "Newtons"},
    {"word": "", "sentence": "What is energy?",
     "options": ["The ability to do work or cause change", "The amount of matter in an object", "The pull of gravity", "The distance an object travels"],
     "answer": "The ability to do work or cause change"},
    {"word": "", "sentence": "Kinetic energy is the energy of ______.",
     "options": ["Still objects", "Motion", "Heat", "Sound"],
     "answer": "Motion"},
    {"word": "", "sentence": "Potential energy is ______.",
     "options": ["Energy of motion", "Stored energy", "Sound energy", "Light energy"],
     "answer": "Stored energy"},
    {"word": "", "sentence": "A ball at the top of a hill has mostly:",
     "options": ["Kinetic energy", "Potential energy", "Electrical energy", "Thermal energy"],
     "answer": "Potential energy"},
    {"word": "", "sentence": "As a ball rolls down a hill, potential energy ______ and kinetic energy ______.",
     "options": ["Decreases, increases", "Increases, decreases", "Stays the same, stays the same", "Increases, increases"],
     "answer": "Decreases, increases"},
    {"word": "", "sentence": "The faster something moves, the more ______ energy it has.",
     "options": ["Heat", "Kinetic", "Potential", "Chemical"],
     "answer": "Kinetic"},
    {"word": "", "sentence": "A stretched rubber band has what kind of energy?",
     "options": ["Kinetic", "Elastic potential", "Gravitational potential", "Chemical"],
     "answer": "Elastic potential"},
    {"word": "", "sentence": "If you drop an object from a height, which energy transformation happens?",
     "options": ["Kinetic to potential", "Potential to kinetic", "Electrical to heat", "Sound to light"],
     "answer": "Potential to kinetic"},
    {"word": "", "sentence": "When all forces on an object are balanced, what happens?",
     "options": ["It speeds up", "It slows down", "It keeps moving at the same speed", "It changes direction"],
     "answer": "It keeps moving at the same speed"},
    {"word": "", "sentence": "When you jump off a step, gravity pulls you down. What is the reaction force?",
     "options": ["The air pushing up", "The ground pushing back on you", "Friction from your shoes", "Your motion forward"],
     "answer": "The ground pushing back on you"},
    {"word": "", "sentence": "If you double the mass of an object but apply the same force, its acceleration will:",
     "options": ["Stay the same", "Double", "Be cut in half", "Become zero"],
     "answer": "Be cut in half"}
]

def get_shuffled_questions():
    qs = [q.copy() for q in questions_master]
    for q in qs:
        opts = q["options"][:]
        random.shuffle(opts)
        q["options"] = opts
    random.shuffle(qs)
    return qs

questions = get_shuffled_questions()

score = 0
current_q = 0
buttons = []
showing_feedback = False
feedback_symbol = ""
feedback_text = ""
feedback_time = 0
game_state = "home"

class Button:
    def __init__(self, x, y, w, h, text, color, hover_color):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.color = color
        self.hover_color = hover_color

    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos()
        hovering = self.rect.collidepoint(mouse_pos)
        color = self.hover_color if hovering else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        text_surf = OPTION_FONT.render(self.text, True, BLACK)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)
        return hovering

    def is_clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos)

play_button = Button(WIDTH//2 - 150, HEIGHT//2, 300, 80, "Play", YELLOW, (255, 200, 0))
replay_button = Button(WIDTH//2 - 150, HEIGHT//2 + 150, 300, 80, "Replay", YELLOW, (255, 200, 0))

running = True
clock = pygame.time.Clock()
arrow_cursor = pygame.cursors.Cursor(pygame.SYSTEM_CURSOR_ARROW)
hand_cursor = pygame.cursors.Cursor(pygame.SYSTEM_CURSOR_HAND)
pygame.mouse.set_cursor(arrow_cursor)

while running:
    screen.fill(WHITE)
    mouse_over_button = False

    if game_state == "home":
        title = TITLE_FONT.render("Global Geography Challenge", True, BLUE)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//3 - 100))
        subtitle = SUB_FONT.render("by Tutor Sakib", True, BLACK)
        screen.blit(subtitle, (WIDTH//2 - subtitle.get_width()//2, HEIGHT//3))
        if play_button.draw(screen):
            mouse_over_button = True

    elif game_state == "playing":
        if current_q < len(questions):
            q = questions[current_q]
            progress_text = PROGRESS_FONT.render(f"Question {current_q+1} of {len(questions)}", True, BLACK)
            screen.blit(progress_text, (WIDTH - progress_text.get_width() - 20, 20))

            if not showing_feedback:
                sentence_words = q["sentence"].split(" ")
                x_offset = 50
                y_offset = 180
                for w in sentence_words:
                    surf = SENTENCE_FONT.render(w + " ", True, BLACK)
                    screen.blit(surf, (x_offset, y_offset))
                    x_offset += surf.get_width()
                    if x_offset > WIDTH - 100:
                        x_offset = 50
                        y_offset += 45

                if not buttons:
                    for i, opt in enumerate(q["options"]):
                        btn = Button(WIDTH//2 - 200, 400 + i*90, 400, 60, opt, YELLOW, (255, 200, 0))
                        buttons.append(btn)
                for btn in buttons:
                    if btn.draw(screen):
                        mouse_over_button = True
            else:
                elapsed = pygame.time.get_ticks() - feedback_time
                if elapsed < 1000:
                    screen.fill(WHITE)
                    if feedback_symbol == "correct":
                        check_rect = check_img.get_rect(center=(WIDTH//2, HEIGHT//2))
                        screen.blit(check_img, check_rect)
                    else:
                        screen.fill(RED)
                        correct_surf = SENTENCE_FONT.render(feedback_text, True, WHITE)
                        correct_rect = correct_surf.get_rect(center=(WIDTH//2, HEIGHT//2))
                        screen.blit(correct_surf, correct_rect)
                else:
                    showing_feedback = False
                    buttons = []
                    current_q += 1
        else:
            game_state = "end"

    elif game_state == "end":
        end_text = TITLE_FONT.render(f"Game Over! Score: {score}/{len(questions)}", True, BLUE)
        screen.blit(end_text, (WIDTH//2 - end_text.get_width()//2, HEIGHT//2 - 150))
        percent = score / len(questions)
        msg = "Keep practicing your science skills!" if percent <= 0.5 else "Great job, scientist!"
        color = RED if percent <= 0.5 else GREEN
        msg_text = WORD_FONT.render(msg, True, color)
        screen.blit(msg_text, (WIDTH//2 - msg_text.get_width()//2, HEIGHT//2))
        if replay_button.draw(screen):
            mouse_over_button = True

    pygame.mouse.set_cursor(hand_cursor if mouse_over_button else arrow_cursor)

    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            running = False

        if game_state == "home":
            if play_button.is_clicked(event):
                game_state = "playing"
                score = 0
                current_q = 0
                questions = get_shuffled_questions()
                buttons = []

        elif game_state == "playing" and current_q < len(questions) and not showing_feedback:
            for btn in buttons:
                if btn.is_clicked(event):
                    if btn.text == questions[current_q]["answer"]:
                        score += 1
                        feedback_symbol = "correct"
                        feedback_text = ""
                    else:
                        feedback_symbol = "wrong"
                        feedback_text = "Correct answer: " + questions[current_q]["answer"]
                    showing_feedback = True
                    feedback_time = pygame.time.get_ticks()

        elif game_state == "end":
            if replay_button.is_clicked(event):
                game_state = "playing"
                score = 0
                current_q = 0
                questions = get_shuffled_questions()
                buttons = []

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()

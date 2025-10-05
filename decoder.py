import pygame, tkinter, sys
from tkinter import filedialog
from kerple_entropy import decode_kerple_entropy as decode

pygame.init()
tkinter.Tk().withdraw()

WIDTH, HEIGHT = 700, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Kerple Decoder")

font = pygame.font.SysFont(None, 24)
file_path = None
status_message = ''
status_color = pygame.Color('white')
decoded_text = ''
show_button = False
show_text = False

decode_btn = pygame.Rect(50, 100, 150, 32)
file_btn = pygame.Rect(220, 100, 150, 32)
reveal_btn = pygame.Rect(400, 100, 150, 32)

def draw_button(rect, label):
    pygame.draw.rect(screen, pygame.Color('gray'), rect)
    txt = font.render(label, True, pygame.Color('white'))
    screen.blit(txt, (rect.x + 10, rect.y + 5))

while True:
    screen.fill((10, 10, 10))

    draw_button(file_btn, "Select File")
    draw_button(decode_btn, "Decode File")

    if show_button:
        draw_button(reveal_btn, "Reveal Lore")

    if show_text:
        lines = decoded_text.split("\n")
        y_offset = 200
        for line in lines:
            rendered = font.render(line, True, pygame.Color("green"))
            screen.blit(rendered, (50, y_offset))
            y_offset += 30  # spacing between lines

    status_surface = font.render(status_message, True, status_color)
    screen.blit(status_surface, (50, 150))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if file_btn.collidepoint(event.pos):
                file_path = filedialog.askopenfilename(filetypes=[("Kerple Files", "*.kerple")])
                status_message = "📂 File selected."
                status_color = pygame.Color("white")
                show_button = False
                show_text = False

            elif decode_btn.collidepoint(event.pos):
                if not file_path:
                    status_message = "⚠️ No file selected."
                    status_color = pygame.Color("orange")
                else:
                    try:
                        result = decode(file_path)
                        decoded_text = result["content"]
                        status_message = "✅ Decoded successfully."
                        status_color = pygame.Color("green")
                        show_button = True
                        show_text = False
                    except Exception as e:
                        status_message = f"❌ Decode failed: {e}"
                        status_color = pygame.Color("red")
                        show_button = False
                        show_text = False

            elif show_button and reveal_btn.collidepoint(event.pos):
                show_text = True

    pygame.display.flip()

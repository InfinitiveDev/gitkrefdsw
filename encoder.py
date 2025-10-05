import pygame, tkinter, sys
from tkinter import filedialog
from kerple_entropy import encode_kerple_entropy  # Make sure kerple_entropy.py is in the same folder

pygame.init()
tkinter.Tk().withdraw()

WIDTH, HEIGHT = 600, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Kerple Encoder")

font = pygame.font.SysFont(None, 24)
input_box = pygame.Rect(50, 50, 500, 32)
color_inactive = pygame.Color('lightskyblue3')
color_active = pygame.Color('dodgerblue2')
color = color_inactive
active = False
text = ''
folder_path = None

status_message = ""
status_color = pygame.Color("white")

def draw_button(rect, label):
    pygame.draw.rect(screen, pygame.Color('gray'), rect)
    txt = font.render(label, True, pygame.Color('white'))
    screen.blit(txt, (rect.x + 10, rect.y + 5))

encode_btn = pygame.Rect(50, 100, 150, 32)
folder_btn = pygame.Rect(220, 100, 150, 32)

while True:
    screen.fill((30, 30, 30))
    txt_surface = font.render(text, True, color)
    width = max(500, txt_surface.get_width()+10)
    input_box.w = width
    screen.blit(txt_surface, (input_box.x+5, input_box.y+5))
    pygame.draw.rect(screen, color, input_box, 2)

    draw_button(encode_btn, "Encode & Save")
    draw_button(folder_btn, "Select Folder")

    # Status message overlay
    status_surface = font.render(status_message, True, status_color)
    screen.blit(status_surface, (50, 150))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if input_box.collidepoint(event.pos):
                active = not active
            else:
                active = False
            color = color_active if active else color_inactive

            if encode_btn.collidepoint(event.pos):
                if not folder_path:
                    status_message = "⚠️ No folder selected."
                    status_color = pygame.Color("orange")
                    print("No folder selected.")
                elif not text:
                    status_message = "⚠️ No text entered."
                    status_color = pygame.Color("orange")
                    print("No text entered.")
                else:
                    try:
                        encoded = encode_kerple_entropy(text)
                        save_path = f"{folder_path}/output.kerple"
                        with open(save_path, "wb") as f:
                            f.write(encoded)
                        status_message = f"✅ Saved to {save_path}"
                        status_color = pygame.Color("green")
                        print(f"Saved successfully to {save_path}")
                    except Exception as e:
                        status_message = f"❌ Save failed: {e}"
                        status_color = pygame.Color("red")
                        print("Save failed:", e)

            if folder_btn.collidepoint(event.pos):
                folder_path = filedialog.askdirectory()
                print("Selected folder:", folder_path)

        elif event.type == pygame.KEYDOWN:
            if active:
                if event.key == pygame.K_RETURN:
                    text = ''
                elif event.key == pygame.K_BACKSPACE:
                    text = text[:-1]
                else:
                    text += event.unicode

    pygame.display.flip()

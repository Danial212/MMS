import pygame

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (150, 150, 150)
BLUE = (70, 130, 180)
GREEN = (60, 179, 113)
RED = (220, 80, 80)


class Button:
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.is_hovered = False
        self.font = pygame.font.Font(None, 24)

    def draw(self, surface):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(surface, color, self.rect, border_radius=5)
        pygame.draw.rect(surface, BLACK, self.rect, 2, border_radius=5)

        text_surf = self.font.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                return True
        return False


class ImageButton:
    def __init__(self, x, y, width, height, color, icon_type):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.hover_color = tuple(min(c + 30, 255) for c in color)
        self.is_hovered = False
        self.icon_type = icon_type

    def draw_icon(self, surface):
        center_x, center_y = self.rect.center

        if self.icon_type == "start":
            # Draw play triangle
            points = [
                (center_x - 8, center_y - 10),
                (center_x - 8, center_y + 10),
                (center_x + 12, center_y)
            ]
            pygame.draw.polygon(surface, WHITE, points)

        elif self.icon_type == "stop":
            # Draw stop square
            square_rect = pygame.Rect(center_x - 8, center_y - 8, 16, 16)
            pygame.draw.rect(surface, WHITE, square_rect)

        elif self.icon_type == "reset":
            # Draw reset circular arrow
            pygame.draw.arc(surface, WHITE,
                            pygame.Rect(center_x - 10, center_y - 10, 20, 20),
                            0.5, 6, 3)
            # Arrow head
            pygame.draw.polygon(surface, WHITE, [
                (center_x + 10, center_y - 8),
                (center_x + 10, center_y - 2),
                (center_x + 15, center_y - 5)
            ])

    def draw(self, surface):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(surface, color, self.rect, border_radius=5)
        pygame.draw.rect(surface, BLACK, self.rect, 2, border_radius=5)
        self.draw_icon(surface)

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                return True
        return False


class Toolbar:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.surface = pygame.Surface((width, height))
        self.font_title = pygame.font.Font(None, 32)
        self.font_info = pygame.font.Font(None, 20)

        # Create buttons
        self.buttons = []
        self.buttons.append(ImageButton(10, 10, 60, 60, GREEN, "start"))
        self.buttons.append(ImageButton(80, 10, 60, 60, RED, "stop"))
        self.buttons.append(ImageButton(150, 10, 60, 60, BLUE, "reset"))

        self.text_buttons = []
        self.text_buttons.append(Button(450, 20, 80, 35, "Clear", DARK_GRAY, GRAY))
        self.text_buttons.append(Button(540, 20, 90, 35, "Settings", BLUE, (100, 160, 210)))

        self.status = "Ready"

    def draw(self, surface):
        # Draw toolbar background
        self.surface.fill(GRAY)
        pygame.draw.line(self.surface, BLACK, (0, self.height - 1),
                         (self.width, self.height - 1), 2)

        # Draw title
        title = self.font_title.render("A* Pathfinder", True, BLACK)
        self.surface.blit(title, (230, 15))

        # Draw status text
        status_text = self.font_info.render(f"Status: {self.status}", True, BLACK)
        self.surface.blit(status_text, (230, 55))

        # Draw all buttons
        for btn in self.buttons:
            btn.draw(self.surface)
        for btn in self.text_buttons:
            btn.draw(self.surface)

        # Blit toolbar to main surface
        surface.blit(self.surface, (0, 0))

    def handle_event(self, event):
        # Handle image buttons
        for i, btn in enumerate(self.buttons):
            if btn.handle_event(event):
                if i == 0:
                    self.status = "Running..."
                    print("Start clicked")
                elif i == 1:
                    self.status = "Stopped"
                    print("Stop clicked")
                elif i == 2:
                    self.status = "Reset"
                    print("Reset clicked")

        # Handle text buttons
        for i, btn in enumerate(self.text_buttons):
            if btn.handle_event(event):
                if i == 0:
                    self.status = "Cleared"
                    print("Clear clicked")
                elif i == 1:
                    print("Settings clicked")

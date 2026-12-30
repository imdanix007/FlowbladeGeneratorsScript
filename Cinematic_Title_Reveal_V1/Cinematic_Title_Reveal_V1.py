"""
Cinematic Title Reveal - Flowblade 2.24 Fluxity Generator
Compatibility rewrite based on the working Cinematic_Title_Reveal_v2.py structure.
GPL-3.0-or-later

Features:
- Centered title and optional subtitle (enter on separate lines)
- Fade, scale, slide-up, slide-left and fade-only entrance
- Animated blue accent underline
- Optional translucent dark background plate

Uses the Fluxity editor types and Pango drawing API from the known-working
v2 generator to avoid unsupported editor-control / render initialization issues.
"""
from gi.repository import Pango
import fluxity

ANIMATION_FADE_SCALE = 0
ANIMATION_SLIDE_UP = 1
ANIMATION_SLIDE_LEFT = 2
ANIMATION_ZOOM = 3
ANIMATION_FADE_ONLY = 4

PLATE_OFF = 0
PLATE_ON = 1
ACCENT_OFF = 0
ACCENT_ON = 1


def init_script(fctx):
    fctx.set_name("Cinematic Title Reveal")
    fctx.set_version(2)
    fctx.set_author("Custom Fluxity Generator")

    # Keep controls to the editor types used by the verified v2 script.
    fctx.add_editor("Title Text", fluxity.EDITOR_TEXT_AREA,
                    "YOUR TITLE HERE")
    fctx.add_editor("Pos X", fluxity.EDITOR_INT, 100)
    fctx.add_editor("Pos Y", fluxity.EDITOR_INT, 100)
    fctx.add_editor("Centering", fluxity.EDITOR_OPTIONS,
                    (1, ["Off", "Center", "Center Horizontal", "Center Vertical"]))
    fctx.add_editor("Animation", fluxity.EDITOR_OPTIONS,
                    (0, ["Fade + Scale", "Slide Up + Fade", "Slide Left + Fade",
                         "Zoom + Fade", "Fade Only"]))
    fctx.add_editor("Reveal Frames", fluxity.EDITOR_INT, 24)
    fctx.add_editor("Start Scale (%)", fluxity.EDITOR_FLOAT, 80.0)
    fctx.add_editor("Slide Distance", fluxity.EDITOR_INT, 90)
    fctx.add_editor("Line Gap", fluxity.EDITOR_INT, 12)
    fctx.add_editor("Accent Line", fluxity.EDITOR_OPTIONS,
                    (1, ["Off", "On"]))
    fctx.add_editor("Background Plate", fluxity.EDITOR_OPTIONS,
                    (0, ["Off", "On"]))
    fctx.add_editor("Font", fluxity.EDITOR_PANGO_FONT,
                    fluxity.EDITOR_PANGO_FONT_DEFAULT_VALUES)


def init_render(fctx):
    text = fctx.get_editor_value("Title Text")
    font_data = fctx.get_editor_value("Font")
    animation = fctx.get_editor_value("Animation")
    reveal_frames = fctx.get_editor_value("Reveal Frames")
    start_scale = fctx.get_editor_value("Start Scale (%)")
    slide_distance = fctx.get_editor_value("Slide Distance")
    line_gap = fctx.get_editor_value("Line Gap")
    accent = fctx.get_editor_value("Accent Line")
    plate = fctx.get_editor_value("Background Plate")

    renderer = CinematicTitle(text, font_data, animation, reveal_frames,
                              start_scale, slide_distance, line_gap,
                              accent, plate)
    fctx.set_data_obj("cinematic_title", renderer)


def render_frame(frame, fctx, w, h):
    cr = fctx.get_frame_cr()
    x = fctx.get_editor_value("Pos X")
    y = fctx.get_editor_value("Pos Y")
    renderer = fctx.get_data_obj("cinematic_title")
    renderer.draw_text(fctx, frame, cr, x, y)


class CinematicTitle:
    def __init__(self, text, font_data, animation, reveal_frames,
                 start_scale, slide_distance, line_gap, accent, plate):
        self.text = text
        self.lines = text.splitlines()
        self.font_data = font_data
        self.animation = int(animation)
        self.reveal_frames = max(1, int(reveal_frames))
        self.start_scale = max(1.0, float(start_scale)) / 100.0
        self.slide_distance = int(slide_distance)
        self.line_gap = int(line_gap)
        self.accent = int(accent) == ACCENT_ON
        self.plate = int(plate) == PLATE_ON

    @staticmethod
    def ease_out_cubic(value):
        value = max(0.0, min(1.0, value))
        return 1.0 - (1.0 - value) ** 3

    def draw_text(self, fctx, frame, cr, x, y):
        layouts = []
        for line_text in self.lines:
            layout = fctx.create_text_layout(self.font_data)
            layout.create_pango_layout(cr, line_text)
            layouts.append(layout)
        if not layouts:
            return

        max_width, total_height = self.get_text_area_size(layouts)
        x, y = self.get_constrained_pos(fctx, x, y, max_width, total_height)
        alignment = layouts[0].get_pango_alignment()
        positions = []
        current_y = y
        for layout in layouts:
            line_w, line_h = layout.get_pixel_size()
            if alignment == Pango.Alignment.CENTER:
                line_x = x + max_width / 2.0 - line_w / 2.0
            elif alignment == Pango.Alignment.RIGHT:
                line_x = x + max_width - line_w
            else:
                line_x = x
            positions.append((line_x, current_y))
            current_y += line_h + self.line_gap

        progress = self.ease_out_cubic(float(frame) / self.reveal_frames)
        alpha = max(0.0, min(1.0, float(frame) / self.reveal_frames))
        scale = 1.0
        offset_x = offset_y = 0.0

        if self.animation == ANIMATION_FADE_SCALE:
            scale = self.start_scale + (1.0 - self.start_scale) * progress
        elif self.animation == ANIMATION_SLIDE_UP:
            offset_y = self.slide_distance * (1.0 - progress)
        elif self.animation == ANIMATION_SLIDE_LEFT:
            offset_x = -self.slide_distance * (1.0 - progress)
        elif self.animation == ANIMATION_ZOOM:
            scale = 0.25 + 0.75 * progress
        elif self.animation == ANIMATION_FADE_ONLY:
            scale = 1.0

        # Draw optional background plate behind the text.
        if self.plate:
            pad_x, pad_y = 42, 28
            cr.save()
            cr.set_source_rgba(0.025, 0.035, 0.06, 0.82 * alpha)
            cr.rectangle(x - pad_x + offset_x, y - pad_y + offset_y,
                         max_width + pad_x * 2, total_height + pad_y * 2)
            cr.fill()
            cr.restore()

        cr.save()
        cr.push_group()
        center_x = x + max_width / 2.0 + offset_x
        center_y = y + total_height / 2.0 + offset_y
        cr.translate(center_x, center_y)
        cr.scale(scale, scale)
        cr.translate(-(x + max_width / 2.0), -(y + total_height / 2.0))
        for i, layout in enumerate(layouts):
            layout.draw_layout(fctx, self.lines[i], cr,
                               positions[i][0], positions[i][1])
        cr.pop_group_to_source()
        cr.paint_with_alpha(max(0.0, min(1.0, alpha)))
        cr.restore()

        if self.accent:
            line_w = min(max_width * 0.72, 520) * progress
            line_h = 6
            line_y = y + total_height + 22 + offset_y
            cr.save()
            cr.set_source_rgba(0.12, 0.55, 1.0, alpha)
            cr.rectangle(x + (max_width - line_w) / 2.0 + offset_x,
                         line_y, line_w, line_h)
            cr.fill()
            cr.restore()

    def get_text_area_size(self, layouts):
        max_width = 0
        total_height = 0
        for layout in layouts:
            line_w, line_h = layout.get_pixel_size()
            max_width = max(max_width, line_w)
            total_height += line_h + self.line_gap
        if layouts:
            total_height -= self.line_gap
        return max_width, total_height

    def get_constrained_pos(self, fctx, x, y, width, height):
        screen_w = fctx.get_profile_property(fluxity.PROFILE_WIDTH)
        screen_h = fctx.get_profile_property(fluxity.PROFILE_HEIGHT)
        constraints = fctx.get_editor_value("Centering")
        if constraints in (1, 2):
            x = round(screen_w / 2.0 - width / 2.0)
        if constraints in (1, 3):
            y = round(screen_h / 2.0 - height / 2.0)
        return x, y

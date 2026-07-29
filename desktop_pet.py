# -*- coding: utf-8 -*-
import sys, random, json
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMenu, QWidget
from PyQt5.QtGui import QPixmap, QPainter
from PyQt5.QtCore import Qt, QTimer, QPoint

# PyInstaller onefile support
if getattr(sys, 'frozen', False):
    CACHE_DIR = Path(sys._MEIPASS) / 'pet_frames'
else:
    CACHE_DIR = Path(__file__).parent / 'pet_frames'

ANIM_NAMES = [
    '待机 Idle', '走路 Walk', '跑步 Run', '跳跃 Jump',
    '攻击 Attack', '技能 Skill', '受击 Hit', '死亡 Die',
    '胜利 Victory', '睡觉 Sleep'
]

def load_animations():
    with open(str(CACHE_DIR / 'meta.json'), 'r') as f:
        meta = json.load(f)
    animations = []
    for row in meta['rows']:
        frames = []
        max_w = max(fm['w'] for fm in row)
        max_h = max(fm['h'] for fm in row)
        for fm in row:
            pix = QPixmap(str(CACHE_DIR / fm['file']))
            frames.append({'pixmap': pix, 'w': fm['w'], 'h': fm['h']})
        if frames:
            animations.append({'frames': frames, 'max_w': max_w, 'max_h': max_h})
    return animations

class DesktopPet(QWidget):
    def __init__(self, animations):
        super().__init__()
        self.animations = animations
        self.current_anim = 0
        self.current_frame = 0
        self._dragging = False
        self._drag_offset = QPoint()
        self._locked_anim = -1
        self._free_roam = False
        self._setup_window()
        self._setup_timers()

    def _anim_info(self):
        return self.animations[self.current_anim % len(self.animations)]

    def _frame_info(self):
        anim = self._anim_info()
        return anim['frames'][self.current_frame % len(anim['frames'])]

    def _setup_window(self):
        self.setWindowFlags(
            Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint |
            Qt.Tool | Qt.NoDropShadowWindowHint
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)
        self._apply_anim_size()
        sg = QApplication.primaryScreen().availableGeometry()
        x = sg.left() + (sg.width() - self.width()) // 2
        y = sg.bottom() - self.height() - 100
        self.move(max(sg.left(), x), max(sg.top(), y))
        self.setContextMenuPolicy(Qt.CustomContextMenu)
        self.customContextMenuRequested.connect(self._show_menu)

    def _apply_anim_size(self):
        anim = self._anim_info()
        old_cx = self.x() + self.width() // 2
        old_cy = self.y() + self.height() // 2
        self.setFixedSize(anim['max_w'], anim['max_h'])
        nx = old_cx - self.width() // 2
        ny = old_cy - self.height() // 2
        self.move(nx, ny)
        self._clamp_to_screen()

    def _setup_timers(self):
        self._anim_timer = QTimer(self)
        self._anim_timer.timeout.connect(self._next_frame)
        self._anim_timer.start(130)
        self._wander_timer = QTimer(self)
        self._wander_timer.timeout.connect(self._wander)
        self._wander_timer.start(60)
        self._wander_dx = 0
        self._wander_dy = 0
        self._wander_remain = 0

    def _next_frame(self):
        anim = self._anim_info()
        self.current_frame = (self.current_frame + 1) % len(anim['frames'])
        self.update()

    def _wander(self):
        if self._dragging or not self._free_roam:
            return
        if self._wander_remain <= 0:
            if random.random() < 0.025:
                self._wander_dx = random.choice([-1, 0, 0, 1])
                self._wander_dy = random.choice([-1, 0, 0, 1])
                self._wander_remain = random.randint(15, 60)
        else:
            nx = self.x() + self._wander_dx * 2
            ny = self.y() + self._wander_dy * 2
            self.move(nx, ny)
            self._clamp_to_screen()
            self._wander_remain -= 1

    def _clamp_to_screen(self):
        sg = QApplication.primaryScreen().availableGeometry()
        x, y = self.x(), self.y()
        w, h = self.width(), self.height()
        x = max(sg.left(), min(x, sg.right() - w))
        y = max(sg.top(), min(y, sg.bottom() - h))
        if x != self.x() or y != self.y():
            self.move(x, y)

    def paintEvent(self, event):
        fi = self._frame_info()
        pm = fi['pixmap']
        ox = (self.width() - fi['w']) // 2
        oy = (self.height() - fi['h']) // 2
        painter = QPainter(self)
        painter.drawPixmap(ox, oy, pm)
        painter.end()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._dragging = True
            self._drag_offset = event.pos()

    def mouseMoveEvent(self, event):
        if self._dragging:
            self.move(self.mapToParent(event.pos()) - self._drag_offset)
            self._clamp_to_screen()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._dragging = False

    def _show_menu(self, pos):
        menu = QMenu(self)
        menu.setStyleSheet(
            'QMenu { background: #2c2c2c; color: #e0e0e0; border: 1px solid #555; padding: 4px; }'
            'QMenu::item { padding: 6px 36px 6px 12px; }'
            'QMenu::item:selected { background: #3a7bd5; border-radius: 3px; }'
            'QMenu::separator { height: 1px; background: #444; margin: 4px 8px; }'
            'QMenu::indicator { width: 16px; height: 16px; margin-left: 4px; }'
        )
        for i in range(len(self.animations)):
            name = ANIM_NAMES[i] if i < len(ANIM_NAMES) else 'Action ' + str(i)
            n = len(self.animations[i]['frames'])
            action = menu.addAction(name + '  [' + str(n) + '帧]')
            action.setCheckable(True)
            action.setChecked(self._locked_anim == i)
            action.triggered.connect(lambda checked, idx=i: self._on_anim_toggle(idx, checked))
        menu.addSeparator()
        roam_action = menu.addAction('长征自由走动')
        roam_action.setCheckable(True)
        roam_action.setChecked(self._free_roam)
        roam_action.triggered.connect(self._on_roam_toggle)
        menu.addSeparator()
        quit_action = menu.addAction('退出')
        quit_action.triggered.connect(QApplication.quit)
        menu.exec_(self.mapToGlobal(pos))

    def _on_anim_toggle(self, idx, checked):
        if checked:
            self._locked_anim = idx
            self.current_anim = idx
        else:
            self._locked_anim = -1
            self.current_anim = 0
        self.current_frame = 0
        self._apply_anim_size()
        self.update()

    def _on_roam_toggle(self, checked):
        self._free_roam = checked

def main():
    print('长征桌面宠物')
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(True)
    # Set app icon from pet_frames
    icon_path = str(CACHE_DIR / 'anim00_frame00.png')
    from PyQt5.QtGui import QIcon
    app.setWindowIcon(QIcon(icon_path))
    animations = load_animations()
    total = sum(len(a['frames']) for a in animations)
    print('已加载 ' + str(len(animations)) + ' 个动作 (' + str(total) + ' 帧)')
    pet = DesktopPet(animations)
    pet.show()
    print('运行中 - 右键菜单 | 左键拖拽')
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()

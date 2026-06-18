info.set_score(0)

player = sprites.create(img("""
    . . 5 5 5 . .
    . 5 5 5 5 5 .
    . 5 f 5 f 5 .
    . 5 5 5 5 5 .
    . . 5 5 5 . .
"""), SpriteKind.player)

player.ay = 500

def on_update():
    if controller.left.is_pressed():
        player.ax = -300
    elif controller.right.is_pressed():
        player.ax = 300
    else:
        player.ax = 0
        player.vx *= 0.8

game.on_update(on_update)

def on_a_pressed():
    if player.is_hitting_tile(CollisionDirection.BOTTOM):
        player.vy = -250

controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)
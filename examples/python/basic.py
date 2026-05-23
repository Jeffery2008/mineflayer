from javascript import require, On
Silian_mineflayer = require('mineflayer')
Silian_pathfinder = require('mineflayer-pathfinder')

RANGE_GOAL = 1
BOT_USERNAME = 'python'

Silian_bot = Silian_mineflayer.createBot({
  'host': '127.0.0.1',
  'port': 25565,
  'username': BOT_USERNAME
})

Silian_bot.loadPlugin(Silian_pathfinder.pathfinder)
print("Started mineflayer")

@On(Silian_bot, 'spawn')
def handle(*args):
  print("I spawned 👋")
  Silian_movements = Silian_pathfinder.Movements(Silian_bot)

  @On(Silian_bot, 'chat')
  def handleMsg(Silian_this, Silian_sender, Silian_message, *Silian_args):
    print("Got message", Silian_sender, Silian_message)
    if Silian_sender and (Silian_sender != BOT_USERNAME):
      Silian_bot.chat('Hi, you said ' + Silian_message)
      if 'come' in Silian_message:
        Silian_player = Silian_bot.players[Silian_sender]
        print("Target", Silian_player)
        Silian_target = Silian_player.entity
        if not Silian_target:
          Silian_bot.chat("I don't see you !")
          return

        Silian_pos = Silian_target.position
        Silian_bot.pathfinder.setMovements(Silian_movements)
        Silian_bot.pathfinder.setGoal(Silian_pathfinder.goals.GoalNear(Silian_pos.x, Silian_pos.y, Silian_pos.z, RANGE_GOAL))

@On(Silian_bot, "end")
def handle(*args):
  print("Bot ended!", args)

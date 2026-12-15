-- the screen states behind the portfolio image pack (docs/portfolio-media/index.md).
-- Same format as test/screens.lua, for Weft's preview tool:
--
--   python3 tools/norns-harness/screens.py <rotere> --scenes <rotere>/docs/portfolio-media/build/scenes.lua --out <dir>
--
-- Every state is reached with the keys and encoders a player would use, from a fixed
-- seed, so a run on the same platform draws the same pixels. No cpu readout (a dev
-- overlay) in any shot.

return {
  script = "rotere.lua",
  options = {engine_commands = {"pan"}},
  seed = 4,
  scenes = function(sim, shot)
    -- empty: the hexagon turning, nothing in it yet
    sim.enc(1, 30); sim.run(1)
    shot("empty")

    -- six balls in, left to tumble
    for _ = 1, 6 do sim.press(2) end
    sim.run(3)
    shot("main")

    -- K1 held: sides and open show bottom left
    sim.key(1, 1)
    shot("k1 held")

    -- a square, closed (before) and twisted open (after)
    sim.enc(2, -2)
    for _ = 1, 4 do sim.press(2) end
    sim.run(2)
    shot("square closed")
    sim.key(1, 0)
    shot("square")
    sim.key(1, 1)
    for _ = 1, 45 do sim.enc(3, 1); sim.run(0.02) end
    sim.run(0.4)
    shot("square open")
    for _ = 1, 45 do sim.enc(3, -1) end
    sim.key(1, 0)

    -- a full octagon, twenty-four balls, spinning backwards
    sim.press(3)
    sim.key(1, 1); sim.enc(2, 4); sim.key(1, 0)
    for _ = 1, 24 do sim.press(2) end
    sim.enc(1, -60); sim.run(3)
    shot("octagon full backwards")

    -- a triangle, light gravity, a few balls riding the walls
    sim.press(3)
    sim.key(1, 1); sim.enc(2, -5); sim.key(1, 0)
    sim.enc(2, -25)
    for _ = 1, 5 do sim.press(2) end
    sim.enc(1, 50); sim.run(4)
    shot("triangle low gravity")
  end,
}

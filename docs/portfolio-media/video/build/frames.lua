-- one play-through of rotere, a frame every 1/30 s, for the portfolio video.
-- Same format as test/screens.lua, recorded with Weft's screens.lua (README in this folder).
-- Every step is a key or encoder a player would use; seed fixed, so a run on the same
-- platform draws the same frames.

local FPS = 30

return {
  script = "rotere.lua",
  options = {engine_commands = {"pan"}},
  seed = 7,
  scenes = function(sim, shot)
    local n = 0
    local function frames(seconds, each)
      for i = 1, math.floor(seconds * FPS + 0.5) do
        if each then each(i) end
        sim.run(1 / FPS)
        n = n + 1
        shot(string.format("f%04d", n))
      end
    end

    sim.enc(1, 25) -- spinning gently, nothing in it yet
    frames(1.0)
    -- K2 eight times, one ball every 9 frames
    frames(2.7, function(i) if i % 9 == 1 then sim.press(2) end end)
    frames(5.0) -- tumbling
    -- E1 down through zero to spin the other way
    frames(1.8, function(i) sim.enc(1, -1) end)
    frames(1.6)
    -- hold K1: sides down to a square
    sim.key(1, 1)
    frames(1.2, function(i) if i % 18 == 9 then sim.enc(2, -1) end end)
    frames(1.0)
    -- K1 + E3: twist the walls open and let the balls fall out
    frames(1.5, function(i) sim.enc(3, 1) end)
    frames(2.0)
    -- close it again and let go of K1
    frames(1.0, function(i) if i <= 15 then sim.enc(3, -3) end end)
    sim.key(1, 0)
    frames(1.5)
  end,
}

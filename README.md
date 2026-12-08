# Breeze
Breeze™ (.bz) — The easiest first programming language ever. Plain-English syntax with zero scary symbols, built for beginners and kids. Founded by Vermillionthy.

================================================================
               WELCOME TO BREEZE (.bz) - v1.0
        The Easiest First Programming Language Ever!
================================================================

1. HOW TO OPEN & SET UP BREEZE (30 SECONDS)
----------------------------------------------------------------
Step 1: Right-click the "BreezeStudio.zip" folder and click 
        "Extract All..." -> "Extract".
Step 2: Open the extracted folder and double-click "Breeze".
Step 3: If Windows shows a blue "Windows protected your PC" 
        screen, click "More info" -> "Run anyway". 
        (This is normal for brand-new indie apps!)
Step 4: Type your code in the top box and click the green 
        "▶ RUN" button!


2. THE GOLDEN RULES OF BREEZE
----------------------------------------------------------------
* No scary symbols: You don't need quotes (" "), semicolons (;), 
  or strict spacing.
* Use $ to show a variable: If you save a name in "player", 
  type "$player" when you want Breeze to say it.
* Comments: Start any line with // to leave notes for yourself 
  (Breeze ignores // lines).


3. ALL BREEZE COMMANDS (CHEAT SHEET)
----------------------------------------------------------------

[ TALKING, POPUPS & SOUND ]
  say Hello world!          -> Prints text to the bottom box
  say Hi $name!             -> Prints text with your variable
  popup You win!            -> Opens a real Windows alert box
  ask name                  -> Pops up a box to type an answer
  clear                     -> Wipes the output box clean
  beep                      -> Plays a retro computer beep
  wait 2                    -> Pauses for 2 seconds

[ VARIABLES & EASY MATH ]
  set score to 10           -> Creates a variable (number or word)
  set dice to random 1 to 6 -> Picks a random number
  add 5 to score            -> Adds 5 to score
  take 2 from score         -> Subtracts 2 from score

[ LISTS (BACKPACKS) ]
  make list bag             -> Creates an empty list called bag
  add Sword to bag          -> Puts "Sword" inside your bag
  take Sword from bag       -> Removes "Sword" from your bag
  set loot to pick from bag -> Picks a random item from bag
  set total to count bag    -> Counts how many items are in bag

[ LOOPS & DECISIONS ]
  if $score is 10           -> Runs code if true (also works with:
      say Perfect score!       "is not", "over", and "under")
  end

  repeat 3                  -> Repeats everything inside 3 times
      say Breeze rocks!
  end

  while $hp over 0          -> Keeps repeating while true
      take 1 from hp
  end

[ CUSTOM TRICKS (REUSABLE BLOCKS) ]
  teach celebrate           -> Teaches Breeze a new trick
      beep
      popup Hooray!
  end
  do celebrate              -> Runs your custom trick anytime

[ SAVING & ORGANIZING FILES ]
  save $score to best.txt   -> Saves text/numbers to a file
  load best.txt into top    -> Reads a saved file into a variable
  make folder Games         -> Creates a new folder
  rename old.bz to new.bz   -> Renames a file
  move new.bz to Games      -> Moves a file into a folder
  move all game* to Games   -> Moves all matching files at once
  stop                      -> Ends the program right away


4. TRY THIS MINI GAME! (COPY & PASTE INTO BREEZE)
----------------------------------------------------------------
say What is your name?
ask player
set secret to random 1 to 5

say Okay $player, guess my secret number from 1 to 5!
ask guess

if $guess is $secret
    beep
    popup BOOM! You guessed $secret and won, $player!
end

if $guess is not $secret
    say Nice try $player! The secret number was $secret.
end

================================================================
   Click "💾 Save .bz" in Breeze anytime to save your work!
================================================================

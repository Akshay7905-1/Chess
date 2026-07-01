import subprocess
import time
import os
import re

# 1. Start the engine process
engine_path = os.path.join(os.environ.get("HOME"), "Alexander")

engine = subprocess.Popen(
    engine_path,
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    bufsize=1
)

def send_command(command):
    """Sends a text command to the engine."""
    engine.stdin.write(command + "\n")
    engine.stdin.flush()

def get_ranked_moves(position_fen, search_time_ms=1000, num_moves=10):
    """
    Feeds a position to the engine and returns a list of moves 
    ranked from best to worst based on evaluation score.
    """
    # Tell engine to use the standard UCI protocol
    send_command("uci")
    
    # CRITICAL: Tell the engine to calculate multiple lines (Principal Variations)
    send_command(f"setoption name MultiPV value {num_moves}")
    
    # Set the current board position using a FEN string
    send_command(f"position fen {position_fen}")
    
    # Tell the engine to calculate
    send_command(f"go movetime {search_time_ms}")
    
    ranked_lines = {}
    
    # Read the engine output line by line
    while True:
        line = engine.stdout.readline().strip()
        
        # Look for info lines that contain both multipv ranking and the move path (pv)
        if line.startswith("info") and " multipv " in line and " pv " in line:
            parts = line.split()
            
            # Extract the MultiPV rank (1 = best, 2 = second best, etc.)
            mpv_index = parts.index("multipv")
            rank = int(parts[mpv_index + 1])
            
            # Extract the actual move (the first move listed after 'pv')
            pv_index = parts.index("pv")
            move = parts[pv_index + 1]
            
            # Extract score to keep track of quality (optional, but helpful)
            score = "0"
            if "score cp" in line:
                cp_index = parts.index("cp")
                score = parts[cp_index + 1]
            elif "score mate" in line:
                mate_index = parts.index("mate")
                score = f"M{parts[mate_index + 1]}"
            
            # Keep updating the move for this rank (engine refines it as it searches)
            ranked_lines[rank] = {"move": move, "score": score}
            
        elif line.startswith("bestmove"):
            break  # Engine is done thinking
            
    # Sort by the MultiPV rank (1, 2, 3...) to guarantee best-to-worst order
    sorted_moves = [ranked_lines[r]['move'] for r in sorted(ranked_lines.keys())]
    return sorted_moves

# --- Example Usage ---
# Starting standard chess position FEN
start_fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"


#for i, move_data in enumerate(ranked_moves, 1):
    #print(f"Rank {i}: {move_data['move']} (Evaluation: {move_data['score']})")

#print(get_ranked_moves(start_fen))

# Clean up and close the engine when done
if __name__ == "__main__":
    send_command("quit")
    engine.terminate()

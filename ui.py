import time
import sys
import os
import textwrap

COLORS = {
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "magenta": "\033[95m",
    "cyan": "\033[96m",
    "white": "\033[97m",
    "gray": "\033[90m",
    "reset": "\033[0m"
}

def wrap_text(text, width=75):
    paragraphs = text.split('\n')
    wrapped_paragraphs = [textwrap.fill(p, width=width) if p.strip() else '' for p in paragraphs]
    return '\n'.join(wrapped_paragraphs)

def print_header(title, color="white"):
    c = COLORS.get(color, COLORS["reset"])
    print(f"\n{c}" + "=" * 75)
    print(title.center(75))
    print("=" * 75 + COLORS["reset"])

def print_divider(color="white"):
    c = COLORS.get(color, COLORS["reset"])
    print(f"{c}" + "-" * 75 + COLORS["reset"])

def print_text(text, color="white"):
    c = COLORS.get(color, COLORS["reset"])
    print(f"{c}{text}{COLORS['reset']}")

def slow_print(text, delay=0.04, color="white"):
    text = wrap_text(text)
    
    c = COLORS.get(color, COLORS["reset"])
    print(c, end="") 
    
    skip = False
    
    if os.name == 'nt':
        import msvcrt
        while msvcrt.kbhit():
            msvcrt.getch()
            
        for char in text:
            if not skip and msvcrt.kbhit():
                msvcrt.getch()
                skip = True
            
            print(char, end='', flush=True)
            
            if not skip:
                time.sleep(delay)
                
        time.sleep(0.05) 
        while msvcrt.kbhit():
            msvcrt.getch()
            
    else:
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
            
    print(COLORS["reset"])

def pause():
    input("\n[Wciśnij Enter, aby kontynuować...]")
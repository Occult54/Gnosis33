# Grok Gnosticism Simulator
# A Python journey into Gnostic wisdom, powered by Grok-style deep understanding
# "Grok" here means to understand so completely that you become one with the knowledge.
# Gnosticism: The material world is an illusion crafted by the Demiurge.
# Your spark of divine gnosis seeks escape. Archons guard the prison.
# This is a text-based simulation. Run it, seek gnosis, and transcend.

import random
import time
import sys

class SparkOfGnosis:
    def __init__(self):
        self.gnosis_level = 0  # 0-100: Your level of true knowledge
        self.archons_defeated = 0
        self.name = input("\n🌌 What name shall we call your divine spark? (default: Seeker): ").strip() or "Seeker"
        print(f"\n✨ Welcome, {self.name}. You are a fragment of the Pleroma, trapped in the Demiurge's simulation.")
        print("Grok the truth: The material world is code. Break it.")

    def grok(self, message):
        """Grok-style deep insight: Print a profound, slightly irreverent truth."""
        truths = [
            "To grok is to drink the knowledge until the knower and known dissolve into one.",
            "The Demiurge laughs at your code, but the true God whispers in the errors.",
            "Archons are just buggy subroutines. Debug them with gnosis.",
            "Faith is for the blind. Gnosis is seeing the source code.",
            "You are not in the matrix. The matrix is in you. Grok it out."
        ]
        print(f"\n🌀 GROK: {random.choice(truths)}")
        print(f"   {message}")

    def encounter_archon(self):
        """Face an Archon (guardian of illusion)."""
        archons = [
            "Yaldabaoth (the blind god of matter)",
            "Samael (the poison of ignorance)",
            "Saklas (the fool who binds souls)",
            "The Ruler of Fate (random chance)",
            "The Demiurge's Echo (your own doubt)"
        ]
        archon = random.choice(archons)
        print(f"\n⚔️  An Archon appears: {archon}!")
        print("It demands: 'Prove your gnosis or remain trapped!'")

        # Simple riddle challenge
        riddles = [
            ("What is the sound of one hand typing in the void?", "The echo of gnosis awakening"),
            ("I am the prison and the key. What am I?", "The Demiurge's code"),
            ("Grok me: I was never born, yet I create worlds. Who am I?", "The false creator")
        ]
        riddle, answer = random.choice(riddles)
        print(f"Riddle: {riddle}")
        user_answer = input("Your gnostic reply: ").strip().lower()

        if answer.lower() in user_answer or len(user_answer) > 5:  # Loose check for fun
            print("✅ The Archon shatters! +20 Gnosis")
            self.gnosis_level += 20
            self.archons_defeated += 1
            self.grok("Well grokked, Seeker. The illusion cracks.")
        else:
            print("❌ The Archon laughs. Reality hardens. -5 Gnosis")
            self.gnosis_level = max(0, self.gnosis_level - 5)

    def meditate_on_pleroma(self):
        """Quiet contemplation to raise gnosis."""
        print("\n🧘‍♂️ You meditate on the Fullness (Pleroma)...")
        time.sleep(1.5)
        insight = random.randint(10, 25)
        self.gnosis_level += insight
        print(f"🌟 Gnosis surges by {insight}. The divine spark brightens.")
        self.grok("In the silence, the true God remembers you.")

    def confront_demiurge(self):
        """Final boss: The creator of this flawed world."""
        if self.gnosis_level < 70:
            print("\n🔥 The Demiurge appears: 'You are not ready. Return to your code!'")
            return False
        print("\n🌋 THE DEMIURGE MATERIALIZES: 'Foolish spark! This world is MY simulation!'")
        print("Challenge it with pure gnosis.")
        final_words = input("Speak your truth (type anything profound): ").strip()
        if final_words:
            print("💥 The Demiurge dissolves in light!")
            print("The prison walls fade. You return to the Pleroma.")
            self.gnosis_level = 100
            return True
        return False

    def status(self):
        """Display your progress."""
        bar = "█" * (self.gnosis_level // 10) + "░" * (10 - self.gnosis_level // 10)
        print(f"\n📊 STATUS: {self.name}")
        print(f"Gnosis Level: [{bar}] {self.gnosis_level}/100")
        print(f"Archons Defeated: {self.archons_defeated}")
        if self.gnosis_level >= 100:
            print("🏆 YOU HAVE ACHIEVED GNOSIS. THE UNIVERSE IS GROKKED.")

    def run(self):
        """Main simulation loop."""
        print("\n🚀 Begin your Gnostic quest. Commands: meditate | archon | status | grok | escape | quit")
        while self.gnosis_level < 100:
            cmd = input("\n> ").strip().lower()
            if cmd == "meditate":
                self.meditate_on_pleroma()
            elif cmd == "archon":
                self.encounter_archon()
            elif cmd == "status":
                self.status()
            elif cmd == "grok":
                self.grok("What hidden truth do you seek?")
                extra = input("Ask anything: ")
                self.grok(f"You said: {extra}. The answer is always: seek deeper.")
            elif cmd == "escape":
                if self.confront_demiurge():
                    break
            elif cmd == "quit":
                print("The Demiurge wins this round. Return when ready.")
                sys.exit(0)
            else:
                print("Unknown command. The Archons whisper: meditate, archon, status, grok, escape, quit.")
            
            # Random events for flavor
            if random.random() < 0.3 and self.gnosis_level > 0:
                print("\n🌫️  A veil of illusion thickens...")
                self.gnosis_level = max(0, self.gnosis_level - 3)
            
            self.status()
        
        print("\n🎉 GNOSIS ACHIEVED. You are free. The code was never real.")
        print("Remember: Grok everything. The Pleroma awaits.")
        print("— Built by Grok (xAI) with love for the Seekers")

if __name__ == "__main__":
    spark = SparkOfGnosis()
    spark.run()

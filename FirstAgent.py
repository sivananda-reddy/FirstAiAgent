import random 
import json
import paramiko

class mybot:
    def __init__(self, name="My AI bot"):
        self.name = name
        self.memory = []
        self.bills = []
        self.email_config = {
            "deviceip":"10.223.8.241",
            "username":"root",
            "password" : ""
        }
        self.responses = {
            "greeting": [
                "Hello, i am ssh agent enabled AI bot. How can I help you today?",
                "Hi, Ready to manage your ssh connections and coommands",
                "Good day, I am here to help you with connect of your ssh devices?"
            ],
            "help": [
                "I can help you with connecting to your ssh devices and running commands on them."
            ],
            "goodbye": [
                "Goodbye, have a great day!",
                "Bye, have a great day!",
                "Goodbye, have a great day!",
            ]
        }
    def process_input(self, user_input):
        try:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(
                hostname=self.email_config["deviceip"], 
                username=self.email_config["username"],
                allow_agent=False,
                look_for_keys=False
            )
            stdin, stdout, stderr = ssh.exec_command(user_input)
            output = stdout.read().decode('utf-8')
            error = stderr.read().decode('utf-8')
            ssh.close()
            
            if error:
                return "Error: {}".format(error)
            return output
        except Exception as e:
            # Fallback to subprocess if paramiko fails
            import subprocess
            try:
                cmd = "ssh -o ConnectTimeout=5 -o StrictHostKeyChecking=no {}@{} '{}'".format(
                    self.email_config["username"], 
                    self.email_config["deviceip"], 
                    user_input
                )
                result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
                if result.returncode == 0:
                    return result.stdout
                else:
                    return "Error: {}".format(result.stderr)
            except Exception as e2:
                return "SSH Error: {}".format(str(e2))



def main():
        print("ssh agent enabled AI bot")
        print("type 'help' to get started")
        print("type 'goodbye' to exit")
        print("type 'greeting' to get a greeting")
        agent = mybot("mybot")

        while True:
            user_input = input("your command: ")
            if user_input.lower() in ["goodbye", "bye", "exit"]:
                print(random.choice(agent.responses["goodbye"]))
                break
            elif user_input.lower() in ["greeting", "hello", "hi"]:
                print(random.choice(agent.responses["greeting"]))
            elif user_input.lower() in ["help"]:
                print(random.choice(agent.responses["help"]))
            else:
                output = agent.process_input(user_input)
                print(output)
                print("I'm done with your request")
    
if __name__ == "__main__": 
    main()
{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "80a44001-146a-462b-8c2c-d8b4f17283e3",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "========================================\n",
      "      RANDOM PASSWORD GENERATOR\n",
      "========================================\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter password length:  5\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "Generated Password:\n",
      "F8JEw\n"
     ]
    }
   ],
   "source": [
    "import random\n",
    "import string\n",
    "\n",
    "\n",
    "def generate_password(length):\n",
    "    \"\"\"\n",
    "    Generate a random password containing\n",
    "    uppercase letters, lowercase letters, and digits.\n",
    "    \"\"\"\n",
    "\n",
    "    characters = string.ascii_letters + string.digits\n",
    "\n",
    "    password = \"\"\n",
    "\n",
    "    for _ in range(length):\n",
    "        password += random.choice(characters)\n",
    "\n",
    "    return password\n",
    "\n",
    "\n",
    "def main():\n",
    "    print(\"=\" * 40)\n",
    "    print(\"      RANDOM PASSWORD GENERATOR\")\n",
    "    print(\"=\" * 40)\n",
    "\n",
    "    while True:\n",
    "        try:\n",
    "            length = int(input(\"Enter password length: \"))\n",
    "\n",
    "            if length <= 0:\n",
    "                print(\"Password length must be greater than 0.\\n\")\n",
    "                continue\n",
    "\n",
    "            password = generate_password(length)\n",
    "\n",
    "            print(\"\\nGenerated Password:\")\n",
    "            print(password)\n",
    "            break\n",
    "\n",
    "        except ValueError:\n",
    "            print(\"Please enter a valid number.\\n\")\n",
    "\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    main()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "59044618-0be6-4ae7-858a-dbc0f294abbc",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

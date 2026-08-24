# Library Booking Bot

<!-- Put GIF Here -->

## What is my project?

The Library Booking Bot is an automated bot that can be used to book seats on the NLB library website. It uses Selenium to control the website and automatically fills in the required information at a specific time. The booking date, time and location can also be changed easily in the code.

## Features

* **Automated Seat Booking:** Automatically books a library seat without requiring manual input.
* **Scheduled Booking:** Runs the booking process at a specified time.
* **Customisable Booking:** Allows the booking date and time to be easily changed in the code.
* **Automatic Login:** Automatically login into your account to book the seat.

## Tech Stack

* **Language:** Python
* **Library:** Selenium

## Usage

***NOTE: Currently only works on Windows***

After completing the setup, configure your preferred **library location, booking date, and booking time** in the code. Then, run the program and the bot will automatically log in and book the selected seat at the specified time.


## Getting Started

### Installation

Clone the repository and navigate to the project folder:

```bash
git clone https://github.com/Keruli20/Library-Booking-Bot.git
cd Library-Booking-Bot
```

Create a virtual environment:

```bash
python -m venv .venv
```

**Windows**

```bash
.venv\Scripts\activate
```

<!-- **macOS / Linux**

```bash
source .venv/bin/activate
``` -->

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Configuration

#### Environment Variables

Create a `.env` file in the root directory of the project. This file is used to store your NLB login credentials.

```text
library-booking-bot/
├── .env
├── main.py
├── geckodriver.exe
└── requirements.txt
```

Add your login credentials to the `.env` file:

```env
NLB_USERNAME=your_username
NLB_PASSWORD=your_password
```

Replace `your_username` and `your_password` with your NLB login details.

#### Firefox Location

**Windows only.** Find the location of your Firefox executable and update:

```python
options.binary_location = r"C:\Program Files\Mozilla Firefox\firefox.exe"
```

The default location is usually:

```text
C:\Program Files\Mozilla Firefox\firefox.exe
```

#### Firefox Profile

The bot requires the use of a Firefox profile. It is recommended to create a separate profile for the bot, although you can use your main Firefox profile if preferred.

To find your Firefox profile:

1. Open Firefox.
2. Type `about:profiles` in the address bar.
3. Find the profile you want to use.
4. Copy its **Root Directory**.
5. Replace the profile path in the code:

```python
options.profile = (
    r"C:\Users\<username>\AppData\Roaming\Mozilla\Firefox\Profiles\<profile>"
)
```

> **Note:** Your Firefox profile path will be different from the example above.

### Run

Once everything is configured, run the bot:

```bash
python main.py
```

## Future Improvements

* Convert code from Selenium into PlayWright
* Add MacOS / Linux compatibility


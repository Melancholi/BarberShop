from HairSalon.__init__ import create_instance


app = create_instance()
if __name__ == "__main__":
    app.run(port=5015, debug=True)


    
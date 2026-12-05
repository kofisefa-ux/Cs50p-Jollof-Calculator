import kofi

def main():
    max_num = kofi.parse_max()
    got_right, got_wrong = kofi.run_session(max_num)
    kofi.print_results(got_right, got_wrong)

if __name__ == "__main__":
    main()


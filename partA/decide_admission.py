import logging

def validate_inputs(entrance_score, gpa, has_recommendation, category, extracurricular_score):
    if not isinstance(entrance_score, (int, float)) or not (0 <= entrance_score <= 100):
        raise ValueError("Entrance score must be between 0 and 100")
    
    if not isinstance(gpa, (int, float)) or not (0 <= gpa <= 10):
        raise ValueError("GPA must be between 0 and 10")
    
    if has_recommendation not in ['yes', 'no']:
        raise ValueError("Recommendation must be 'yes' or 'no'")
    
    if category not in ['general', 'obc', 'sc_st']:
        raise ValueError("Category must be 'general', 'obc', or 'sc_st'")
    
    if not isinstance(extracurricular_score, (int, float)) or not (0 <= extracurricular_score <= 10):
        raise ValueError("Extracurricular score must be between 0 and 10")
    
    return True


def get_category_cutoff(category):
    cutoffs = {
        'general': 75,
        'obc': 65,
        'sc_st': 55
    }
    return cutoffs.get(category, 0)


def calculate_bonus_points(has_recommendation, extracurricular_score):
    bonus = 0
    bonus_details = []
    
    if has_recommendation == 'yes':
        bonus += 5
        bonus_details.append("+5 (recommendation)")
    
    if extracurricular_score > 8:
        bonus += 3
        bonus_details.append("+3 (extracurricular)")
    
    return bonus, bonus_details


def decide_admission(entrance_score, gpa, has_recommendation, category, extracurricular_score):
    try:
        validate_inputs(entrance_score, gpa, has_recommendation, category, extracurricular_score)
    except ValueError as e:
        return "REJECTED", f"Invalid input: {str(e)}", [], 0
    
    if entrance_score >= 95:
        return "ADMITTED", "Auto-admitted with scholarship (entrance score >= 95)", [], entrance_score
    
    if gpa < 7.0:
        return "REJECTED", f"GPA requirement not met ({gpa} < 7.0)", [], entrance_score
    
    bonus, bonus_details = calculate_bonus_points(has_recommendation, extracurricular_score)
    effective_score = entrance_score + bonus
    cutoff = get_category_cutoff(category)
    
    if effective_score >= cutoff:
        decision = "ADMITTED"
        admission_type = "Regular" if entrance_score < 95 else "Scholarship"
        reason = f"Meets {category.capitalize()} cutoff ({effective_score} >= {cutoff}) and GPA requirement ({gpa} >= 7.0)"
        return f"{decision} ({admission_type})", reason, bonus_details, effective_score
    elif effective_score >= cutoff - 5:
        return "WAITLISTED", f"Close to {category.capitalize()} cutoff ({effective_score} < {cutoff})", bonus_details, effective_score
    else:
        return "REJECTED", f"Does not meet {category.capitalize()} cutoff ({effective_score} < {cutoff})", bonus_details, effective_score


def get_user_input():
    """Get user input with validation."""
    while True:
        try:
            print("\nEnter student details:")
            
            entrance_score = float(input("Entrance Score (0-100): "))
            gpa = float(input("GPA (0-10): "))
            has_recommendation = input("Has recommendation? (yes/no): ").lower().strip()
            category = input("Category (general/obc/sc_st): ").lower().strip()
            extracurricular_score = float(input("Extracurricular Score (0-10): "))
            
            validate_inputs(entrance_score, gpa, has_recommendation, category, extracurricular_score)
            
            return entrance_score, gpa, has_recommendation, category, extracurricular_score
            
        except ValueError as e:
            print(f"\nError: {e}")
            print("Please try again.")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            raise
        except Exception as e:
            print(f"\nUnexpected error: {e}")
            print("Please try again.")


def setup_logging():
    """Setup logging configuration."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('admission_errors.log'),
            logging.StreamHandler()
        ]
    )


def main():
    setup_logging()
    logger = logging.getLogger(__name__)
    
    print("Student Admission Decision System")
    print("=" * 40)
    
    while True:
        try:
            print("\n" + "-" * 40)
            entrance_score, gpa, has_recommendation, category, extracurricular_score = get_user_input()
            
            print(f"\nEntrance Score: {entrance_score}")
            print(f"GPA: {gpa}")
            print(f"Recommendation: {has_recommendation}")
            print(f"Category: {category}")
            print(f"Extracurricular Score: {extracurricular_score}")
            
            decision, reason, bonus_details, effective_score = decide_admission(
                entrance_score, gpa, has_recommendation, category, extracurricular_score
            )
            
            if bonus_details:
                print(f"\nBonus Applied: {' + '.join(bonus_details)}")
                print(f"Effective Score: {effective_score}")
            
            print(f"\nResult:\n{decision}")
            print(f"Reason: {reason}")
            
            logger.info(f"Admission decision processed: {decision} for entrance_score={entrance_score}, gpa={gpa}")
            
            while True:
                try:
                    choice = input("\nProcess another student? (yes/no): ").lower().strip()
                    if choice in ['yes', 'no']:
                        break
                    else:
                        print("Please enter 'yes' or 'no'.")
                except KeyboardInterrupt:
                    print("\n\nOperation cancelled by user.")
                    return
            
            if choice == 'no':
                print("\nThank you for using the Admission Decision System!")
                break
                
        except KeyboardInterrupt:
            print("\n\nExiting Admission Decision System...")
            break
        except Exception as e:
            logger.error(f"Unexpected error in main: {e}")
            print(f"\nAn unexpected error occurred: {e}")
            print("The system will continue running. Please try again.")
        finally:
            logger.info("Admission Decision System session ended")


if __name__ == "__main__":
    main()

# U1. Som en användare
# vill jag lägga till namn på mig och min motspelare,
# så att vi kan ta tiden på våra drag.

Feature: Lägga till namn på spelare

  Scenario: Lägga till två spelare
    Given spelaren är på startsidan
    When spelaren klickar på knappen "Lägg till spelare"
    And spelaren skriver in "{David}" i textfältet
    And spelaren klickar på knappen "Lägg till spelare"
    Then spelaren "{David}" visas i aktiva rutan
    And "{David}" dyker upp på sidan med texten "0:00.0"
    When spelaren skriver in "{Patrik}" i textfältet
    And spelaren klickar på knappen "Lägg till spelare"
    Then "{Patrik}" dyker upp på sidan med texten "0:00.0"


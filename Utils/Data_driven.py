import openpyxl
from datetime import datetime
import getpass


class ExcelReader:

    def __init__(self, file):
        self.file = file

    # --------------------------------------------------
    # READ TEST DATA
    # --------------------------------------------------

    def get_test_data(self, sheet_name):

        workbook = openpyxl.load_workbook(
            self.file,
            data_only=True
        )

        sheet = workbook[sheet_name]

        # Remove unwanted spaces from Excel headers
        headers = []

        for cell in sheet[1]:

            if cell.value is not None:
                headers.append(
                    str(cell.value).strip()
                )
            else:
                headers.append(None)

        data = []

        for row in sheet.iter_rows(
            min_row=2,
            values_only=True
        ):

            # Ignore completely empty rows
            if all(value is None for value in row):
                continue

            row_data = dict(
                zip(headers, row)
            )

            data.append(row_data)

        workbook.close()

        return data

    # --------------------------------------------------
    # UPDATE TEST EXECUTION DETAILS
    # --------------------------------------------------

    def update_test_result(
        self,
        sheet_name,
        test_id,
        test_result
    ):

        workbook = openpyxl.load_workbook(
            self.file
        )

        sheet = workbook[sheet_name]

        # --------------------------------------------------
        # Read and normalize Excel headers
        # --------------------------------------------------

        headers = {}

        for cell in sheet[1]:

            if cell.value is not None:

                header_name = str(
                    cell.value
                ).strip()

                headers[header_name] = cell.column

        print(
            f"\nExcel Headers Found: {list(headers.keys())}"
        )

        # --------------------------------------------------
        # Validate required columns
        # --------------------------------------------------

        required_columns = [
            "Test_id",
            "Tester Name",
            "Date",
            "Time",
            "Test Result"
        ]

        for column in required_columns:

            if column not in headers:

                workbook.close()

                raise KeyError(
                    f"Column '{column}' not found in "
                    f"Excel sheet '{sheet_name}'. "
                    f"Available columns: {list(headers.keys())}"
                )

        # --------------------------------------------------
        # Tester name
        # --------------------------------------------------

        tester_name = getpass.getuser()

        # --------------------------------------------------
        # Current date and time
        # --------------------------------------------------

        now = datetime.now()

        execution_date = now.strftime(
            "%Y-%m-%d"
        )

        execution_time = now.strftime(
            "%H:%M:%S"
        )

        # --------------------------------------------------
        # Find Test_id column
        # --------------------------------------------------

        test_id_column = headers["Test_id"]

        # --------------------------------------------------
        # Find matching Test ID
        # --------------------------------------------------

        test_found = False

        for row in range(
            2,
            sheet.max_row + 1
        ):

            current_test_id = sheet.cell(
                row=row,
                column=test_id_column
            ).value

            # Strip spaces from Test ID as well
            if current_test_id is not None:

                current_test_id = str(
                    current_test_id
                ).strip()

            if current_test_id == test_id:

                test_found = True

                # ------------------------------------------
                # Column D - Tester Name
                # ------------------------------------------

                sheet.cell(
                    row=row,
                    column=headers["Tester Name"]
                ).value = tester_name

                # ------------------------------------------
                # Column E - Date
                # ------------------------------------------

                sheet.cell(
                    row=row,
                    column=headers["Date"]
                ).value = execution_date

                # ------------------------------------------
                # Column F - Time
                # ------------------------------------------

                sheet.cell(
                    row=row,
                    column=headers["Time"]
                ).value = execution_time

                # ------------------------------------------
                # Column G - Test Result
                # ------------------------------------------

                sheet.cell(
                    row=row,
                    column=headers["Test Result"]
                ).value = test_result

                print(
                    f"\nExcel Updated Successfully"
                )

                print(
                    f"Test ID      : {test_id}"
                )

                print(
                    f"Tester       : {tester_name}"
                )

                print(
                    f"Date         : {execution_date}"
                )

                print(
                    f"Time         : {execution_time}"
                )

                print(
                    f"Test Result  : {test_result}"
                )

                break

        if not test_found:

            workbook.close()

            raise ValueError(
                f"Test ID '{test_id}' was not found "
                f"in sheet '{sheet_name}'"
            )

        # --------------------------------------------------
        # Save Excel
        # --------------------------------------------------

        workbook.save(self.file)

        workbook.close()
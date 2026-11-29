"""
HOW TO run this test:

From the command line:
    execute
    $ python -m unittest -v validation2.py

    You may need to execute python3 (or python3.exe on Windows)

From PyCharm:
    1) under menu item "Run" select "Run" to run validation2 once
    2) under menu item "Run" select "Edit configuration"
    3) in the "Parameters" field, enter -v
    4) run again in PyCharm
"""
import numpy as np
import unittest

from plateelement import PlateElement

class TestPlateElement(unittest.TestCase):
    def create_element(self, test):

        params = {
            'E': test['E'],
            'nu': test['nu']
        }

        element = PlateElement(
            test['X1'],
            test['X2'],
            test['X3'],
            params
        )

        element.setDisp(
            test['U1'],
            test['U2'],
            test['U3']
        )

        return element
    def setUp(self):
            # define sample values
            f = open('examples.csv', 'r')

            # you need to read and organize the test cases
            self.tests = []
            for line in f:

                values = line.strip().split(',')

                # skip the header row
                if values[0] == 'X1x':
                    continue

                test = {
                    'X1': np.array([float(values[0]), float(values[1])]),
                    'X2': np.array([float(values[2]), float(values[3])]),
                    'X3': np.array([float(values[4]), float(values[5])]),

                    'E': float(values[6]),
                    'nu': float(values[7]),

                    'U1': np.array([float(values[8]), float(values[9])]),
                    'U2': np.array([float(values[10]), float(values[11])]),
                    'U3': np.array([float(values[12]), float(values[13])]),

                    'F1': np.array([float(values[14]), float(values[15])]),
                    'F2': np.array([float(values[16]), float(values[17])]),
                    'F3': np.array([float(values[18]), float(values[19])])
                }

                self.tests.append(test)

            f.close()
            print("Number of examples loaded:", len(self.tests))

    def test_F1(self):

        for i, test in enumerate(self.tests):
            with self.subTest(example=i):
                element = self.create_element(test)

                calculated_F1 = element.getF1()

                expected_F1 = test['F1']

                np.testing.assert_allclose(
                    calculated_F1,
                    expected_F1,
                    rtol=1e-5,
                    atol=1e-8
                )

    def test_F2(self):
            for i, test in enumerate(self.tests):
                with self.subTest(example=i):
                    element = self.create_element(test)

                    calculated_F2 = element.getF2()

                    expected_F2 = test['F2']

                    np.testing.assert_allclose(
                        calculated_F2,
                        expected_F2,
                        rtol=1e-5,
                        atol=1e-8
                    )

    def test_F3(self):
        for i, test in enumerate(self.tests):

            with self.subTest(example=i):

                element = self.create_element(test)

                calculated_F3 = element.getF3()

                expected_F3 = test['F3']

                np.testing.assert_allclose(
                    calculated_F3,
                    expected_F3,
                    rtol=1e-5,
                    atol=1e-8
                )

if __name__ == '__main__':
    unittest.main()
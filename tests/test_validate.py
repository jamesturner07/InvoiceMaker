from invoicemaker.validate import validate_dir


def test_sample_valid():
    errs = validate_dir("invoices")
    # sample.yml should be valid under current required fields
    assert not errs, f"expected no validation errors, got: {errs}"


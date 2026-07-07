print("******** Welcome to Invoice Calculator ********")
vendor_name = input("Enter the vendor name:")
invoice_number = (input("Enter the invoice number:"))
invoice_amount = float(input("Enter the invoice amount:"))
gst = float(input("Enter the GST percentage: "))


def calculate_gst(invoice_amount, gst):
    return invoice_amount * (gst/100)
def calculate_total(invoice_amount, gst_amt):
    return invoice_amount + gst_amt
def display_invoice(vendor_name,invoice_number,invoice_amount,gst):
    gst_amount=calculate_gst(invoice_amount, gst)
    total_amount=calculate_total(invoice_amount, gst_amount)
    print("=========================================")
    print("           INVOICE SUMMARY               ")
    print("=========================================")
    print(f"Vendor Name : {vendor_name}")
    print(f"Invoice Number : {invoice_number}")
    print(f"Invoice Amount : {invoice_amount:.2f}")#floating point precision to 2 decimal places use :.2f
    if(invoice_amount >= 50000.00):
        print("Note: Approval is required to process this invoice")
    else:
        print("Note: No approval is required to process this invoice")
    print(f"GST Percentage : {gst}")
    print(f"GST Amount : {gst_amount:.2f}")
    print(f"Total Amount : {total_amount:.2f}")
    print("=========================================")
    print("            Thankyou                     ")
    print("=========================================") 

display_invoice(vendor_name,invoice_number,invoice_amount,gst)   

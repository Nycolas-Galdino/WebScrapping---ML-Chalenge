from app import config
from app.automation import do_scrapping, upload_file_into_sharepoint
from app.file_functions import create_sheet_and_save


def main():
    products = do_scrapping()
    create_sheet_and_save(products)
    if config.SHAREPOINT_URL:
        upload_file_into_sharepoint()


if __name__ == "__main__":
    main()

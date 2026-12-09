import streamlit as st
from reports import (get_total_income, get_total_owed,
                     get_balance_report, get_income_by_month,
                     get_customers_report, get_vehicles_report
                     )
from translations import t
from services import add_customer, find_customer_by_phone, add_vehicle, add_service, add_payment

language = st.sidebar.selectbox("Language/Idioma", ["English", "Español"])
lang = "EN" if language == "English" else "ES"

st.title(t("title", lang))

tab_dashboard, tab_customers, tab_vehicles, tab_services = st.tabs([
    t("tab_dashboard", lang),
    t("tab_customers", lang),
    t("tab_vehicles", lang),
    t("tab_services", lang),
])

with tab_dashboard:
    st.metric(t("total_income", lang), f"${get_total_income():,.2f}")
    st.metric(t("pending_money", lang), f"${get_total_owed():,.2f}")

    st.subheader(t("services_payments", lang))
    st.dataframe(get_balance_report())

    st.subheader(t("income_by_month", lang))
    st.bar_chart(get_income_by_month(), x="month", y="income")

with tab_customers:
    st.subheader(t("new_customer", lang))

    with st.form("customer_form"):
        name = st.text_input(t("name", lang))
        phone = st.text_input(t("phone", lang))
        email = st.text_input(t("email", lang))
        submitted = st.form_submit_button(t("save", lang))

    if submitted:
        name = name.strip()
        phone = phone.strip()

        if name == "" or phone == "":
            st.error(t("error_requierd", lang))
        elif find_customer_by_phone(phone) is not None:
            st.warning(t("error_duplicated", lang))
        else:
            add_customer(name, phone, email)
            st.toast(t("customer_saved", lang))
            st.rerun()

    st.subheader(t("customers", lang))
    st.dataframe(get_customers_report())

with tab_vehicles:
    def customer_label(cid):
        row = customers[customers["id"] == cid].iloc[0]
        return f"{row['name']} - {row['phone']}"

    st.subheader(t("new_vehicle", lang))

    customers = get_customers_report()

    if customers.empty:
        st.info(t("no_customers", lang))
    else:
        with st.form("vehicle_form"):
            customer_id = st.selectbox(
                t("customer", lang),
                customers["id"],
                format_func=customer_label
            )
            make = st.text_input(t("make", lang))
            model = st.text_input(t("model", lang))
            year = st.number_input(
                t("year", lang), min_value=1950, max_value=2030, step=1, value=2010
            )
            vehicle_submitted = st.form_submit_button(t("save", lang))

        if vehicle_submitted:
            make = make.strip()
            model = model.strip()

            if make == "" or model == "":
                st.error(t("error_vehicle_required", lang))
            else:
                add_vehicle(int(customer_id), make, model, int(year))
                st.toast(t("vehicle_saved", lang))
                st.rerun()

    st.subheader(t("vehicles", lang))
    st.dataframe(get_vehicles_report())

with tab_services:
    vehicles = get_vehicles_report()

    def vehicle_label(vid):
        row = vehicles[vehicles["id"] == vid].iloc[0]
        return f"{row['owner']} - {row['make']} {row['model']} {row['year']}"

    st.subheader(t("new_service", lang))

    if vehicles.empty:
        st.info(t("no_vehicles", lang))
    else:
        with st.form("service_form"):
            vehicle_id = st.selectbox(t("vehicle", lang), vehicles["id"], format_func=vehicle_label)
            service_date = st.date_input(t("date", lang))          # hoy por defecto
            description = st.text_input(t("service", lang))
            price = st.number_input(t("price", lang), min_value=0.0, step=1.0)
            next_service = st.text_input(t("next_service", lang))
            initial_payment = st.number_input(t("initial_payment", lang), min_value=0.0, step=1.0)
            service_submitted = st.form_submit_button(t("save", lang))

        if service_submitted:
            description = description.strip()
            next_service = next_service.strip()

            if description == "" or price <= 0:
                st.error(t("error_service_required", lang))
            elif initial_payment > price:
                st.error(t("error_payment_too_high", lang))
            else:
                date_text = service_date.strftime("%Y-%m-%d")
                service_id = add_service(int(vehicle_id), date_text, description, float(price), next_service or None)
                if initial_payment > 0:
                    add_payment(service_id, date_text, float(initial_payment))
                st.toast(t("service_saved", lang))
                st.rerun()

    pending = get_balance_report()
    pending = pending[pending["Balance"] > 0]

    def service_label(sid):
        row = pending[pending["id"] == sid].iloc[0]
        return f"{row['date']} - {row['service']} (${row['Balance']:,.2f})"

    st.subheader(t("new_payment", lang))

    if pending.empty:
        st.info(t("no_pending", lang))
    else:
        with st.form("payment_form"):
            selected_service_id = st.selectbox(t("service_to_pay", lang), pending["id"], format_func=service_label)
            amount = st.number_input(t("amount", lang), min_value=0.0, step=1.0)
            payment_date = st.date_input(t("date", lang))
            payment_submitted = st.form_submit_button(t("save", lang))

        if payment_submitted:
            balance = pending[pending["id"] == selected_service_id].iloc[0]["Balance"]

            if amount <= 0 or amount > balance:
                st.error(t("error_payment_invalid", lang))
            else:
                add_payment(int(selected_service_id), payment_date.strftime("%Y-%m-%d"), float(amount))
                st.toast(t("payment_saved", lang))
                st.rerun()


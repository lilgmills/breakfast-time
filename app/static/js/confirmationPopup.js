let catchConfirmationPopupTimeout;
let catchTextReplace;

function confirmationPopUp(message) {
    const popupNotificationDashboard = document.querySelector("#popup-notification-slide-dashboard")
    

    //reset the style immediately when activated
    
    function resetInstantly(el) {
        el.style.transition = 'none';
        el.classList.replace("active", "inactive");
        void el.offsetHeight;
        el.style.transition = '';
    }

    resetInstantly(popupNotificationDashboard);
    popupNotificationDashboard.classList.replace("inactive", "active")

    const notifText = popupNotificationDashboard.querySelector('#popup-notification')
    notifText.textContent = message;

    clearTimeout(catchConfirmationPopupTimeout);
    clearTimeout(catchTextReplace);
    catchConfirmationPopupTimeout = setTimeout(()=>{
        popupNotificationDashboard.classList.replace("active", "inactive")
        catchTextReplace = setTimeout(()=>{
            notifText.textContent = "";
        }, 2000)

    }, 3000)
}

export {confirmationPopUp, catchConfirmationPopupTimeout, catchTextReplace}
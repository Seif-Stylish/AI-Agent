<html>
    <head>

        <meta name="csrf-token" content="{{ csrf_token() }}">

        <title>@yield('title')</title>

        <!--<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.2.0/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-gH2yIJqKdNHPEq0n4Mqa/HGKIhSkIHeL5AyhkYV8i59U5AR6csBvApHHNl/vI1Bx" crossorigin="anonymous">-->
        <link rel="stylesheet" href="{{url('css/bootstrap.min.css')}}">
        <link rel="stylesheet" href="{{url('css/all.min.css')}}">
        <link rel="stylesheet" href="{{url('css/fontawesome.min.css')}}">
        <link rel="stylesheet" href="{{url('css/style.css')}}" type="text/css">

        <!-- Scripts -->
        {{--<script src="{{ asset('js/app.js') }}" defer></script>--}}

        <!-- Fonts -->
        <!--
        <link rel="dns-prefetch" href="//fonts.gstatic.com">
        <link href="https://fonts.googleapis.com/css?family=Nunito" rel="stylesheet">
        -->

        <!-- Styles -->
        {{--<link href="{{ asset('css/app.css') }}" rel="stylesheet">--}}


        @yield('css')
    </head>
    <body>

        <!-- navbar -->

        <!-- navbar-expand-md -->
        <nav class="navbar navbar-light bg-dark navbar-expand-md">
            <div class="container">
                <li class="nav-item" style="list-style-type: none">
                    <a class="nav-link" href="#">Sedy Kreir</a>
                </li>
                <button class="navbar-toggler" type="button" data-bs-toggle="collapse"
                data-bs-target="#navbarSupportedContent"
                aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation">

                <span class="navbar-toggler-icon"></span>
                </button>
                <div class="collapse navbar-collapse" id="navbarSupportedContent">

                    <ul class="navbar-nav ml-auto mb-2 mb-lg-0">

                            <li class="nav-item">
                                <a class="nav-link text-primary" href="#">Chatbot</a>
                            </li>

                    </ul>
                </div>
            </div>
        </nav>
        
        @yield('content')

        <script src="{{url('js/jquery-3.5.1.js')}}"></script>
        <script src="{{url('js/popper.min.js')}}"></script>
        <script src="{{url('js/bootstrap.min.js')}}"></script>
        <script src="{{url('js/main.js')}}"></script>
        <!-- Scripts -->
        <script src="{{ asset('js/app.js') }}" defer></script>
        @yield('js')
    </body>
</html>